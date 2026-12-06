#include "scan_bridge.hpp"

#include <cassert>
#include <deque>
#include <iostream>

using sidecar::jtag::MpsseTap;
using sidecar::fk33::ScanBridge;
using Bytes = std::vector<uint8_t>;

class ScriptIo final : public sidecar::jtag::Io {
 public:
  void write_exact(const uint8_t* bytes, size_t size) override {
    writes.emplace_back(bytes, bytes + size);
  }

  void read_exact(uint8_t* bytes, size_t size) override {
    if (answers.size() < size) throw std::runtime_error("short scripted USB read");
    for (size_t i = 0; i < size; ++i) {
      bytes[i] = answers.front();
      answers.pop_front();
    }
  }
  void close() noexcept override {}

  void queue_scan(const Bytes& reply) {
    // IR navigation, five-bit sample, exit, update; DR navigation.
    answers.insert(answers.end(), 5, 0);
    answers.insert(answers.end(), reply.begin(), reply.end() - 1);
    answers.push_back(uint8_t(reply.back() << 1));
    answers.push_back(reply.back() & 0x80);
    answers.push_back(0);
  }

  std::deque<uint8_t> answers{0xfa, 0xaa};
  std::vector<Bytes> writes;
};

Bytes frame(uint8_t opcode, uint8_t flags, Bytes payload = {}, unsigned seq = 1) {
  Bytes bytes{0xc2, 0x5a, 1, opcode, flags, 0, uint8_t(seq), uint8_t(seq >> 8),
              uint8_t(payload.size()), 0};
  bytes.insert(bytes.end(), payload.begin(), payload.end());
  uint32_t crc = ~0u;
  for (uint8_t byte : bytes) {
    crc ^= byte;
    for (unsigned i = 0; i < 8; ++i) crc = (crc >> 1) ^ (crc & 1 ? 0xedb88320 : 0);
  }
  for (unsigned i = 0; i < 4; ++i) bytes.push_back(uint8_t(~crc >> (i * 8)));
  return bytes;
}

template <typename F> void refused(F call) {
  bool caught = false;
  try { call(); } catch (const std::runtime_error&) { caught = true; }
  assert(caught);
}

int main() {
  const Bytes status(4, 0), slot(70, 0), hello = frame(1, 0);
  Bytes answer = frame(0x81, 1, {1, 0, 1, 3, 144, 0, 1, 0, 56, 0, 0, 1, 0, 0});
  answer.resize(70, 0);

  ScriptIo io;
  MpsseTap tap(io);
  tap.synchronize_and_configure(100000);
  ScanBridge bridge(tap);
  io.queue_scan(Bytes(14, 0));
  assert(bridge.scan(2, hello) == Bytes(14, 0));
  assert(io.writes[3] == (Bytes{0x3b, 4, 0x03})); // exact USER2 IR
  io.queue_scan({2, 0, 0, 0});
  assert(bridge.scan(3, status)[0] == 2);
  io.queue_scan(answer);
  assert(bridge.scan(1, slot) == answer);
  assert(io.answers.empty());
  std::cout << "PASS USER2 PHK request, USER3 ready, USER1 framed response\n";

  // Check the FTDI 7-bit and TMS-exit read position with a nonzero last byte.
  io.queue_scan({0xa7});
  tap.shift_ir(0x02);
  assert(tap.shift_dr({0}, 8).tdo == Bytes{0xa7});
  std::cout << "PASS MPSSE partial and final-bit receive alignment\n";

  auto rejected = [&](unsigned chain, const Bytes& request) {
    ScriptIo denied;
    MpsseTap device(denied);
    device.synchronize_and_configure(100000);
    ScanBridge gate(device);
    const auto before = denied.writes.size();
    refused([&] { gate.scan(chain, request); });
    refused([&] { gate.scan(2, hello); });
    assert(denied.writes.size() == before);
  };
  rejected(4, {});
  rejected(1, slot);
  rejected(2, frame(0x31, 0, Bytes(144, 0)));
  rejected(2, frame(1, 0, {}, 7));
  Bytes corrupt = hello;
  corrupt.back() ^= 1;
  rejected(2, corrupt);
  std::cout << "PASS five native scan refusal and no-retry controls\n";

  ScriptIo budget;
  MpsseTap capped(budget);
  capped.synchronize_and_configure(100000);
  ScanBridge limited(capped);
  for (unsigned i = 0; i < 128; ++i) {
    budget.queue_scan(status);
    limited.scan(3, status);
  }
  refused([&] { limited.scan(3, status); });
  std::cout << "PASS finite native scan budget\n";
}
