#include "scan_bridge.hpp"

#include <algorithm>
#include <array>

namespace sidecar::fk33 {
namespace {
uint16_t u16(const std::vector<uint8_t>& data, size_t at) {
  return uint16_t(data[at]) | (uint16_t(data[at + 1]) << 8);
}

bool valid_frame(const std::vector<uint8_t>& data, size_t frame_bytes) {
  if (frame_bytes < 14 || frame_bytes > data.size() ||
      data[0] != 0xc2 || data[1] != 0x5a || data[2] != 1 || data[5] != 0 ||
      frame_bytes != size_t(14 + u16(data, 8)))
    return false;
  uint32_t crc = 0xffffffff;
  for (size_t i = 0; i < frame_bytes - 4; ++i) {
    crc ^= data[i];
    for (unsigned bit = 0; bit < 8; ++bit)
      crc = (crc >> 1) ^ ((crc & 1) ? 0xedb88320 : 0);
  }
  crc = ~crc;
  for (size_t i = 0; i < 4; ++i)
    if (data[frame_bytes - 4 + i] != uint8_t(crc >> (8 * i))) return false;
  return true;
}

int request_length(uint8_t opcode) {
  switch (opcode) {
    case 1: return 0;     // HELLO
    case 0x30: return 40; // OPEN
    case 0x31: return 144; // PUT
    case 0x32:
    case 0x33: return 16; // TAKE/CANCEL
    default: return -1;
  }
}

int response_length(uint8_t opcode) {
  switch (opcode) {
    case 1: return 14;
    case 0x30: return 40;
    case 0x31:
    case 0x33: return 16;
    case 0x32: return 56;
    default: return -1;
  }
}

bool zeros(const std::vector<uint8_t>& bytes) {
  return std::all_of(bytes.begin(), bytes.end(), [](uint8_t b) { return b == 0; });
}

constexpr std::array<uint8_t, 4> ir{0, 0x02, 0x03, 0x22};
constexpr std::array<uint8_t, 14> hello{1, 0, 1, 3, 144, 0, 1, 0, 56, 0, 0, 1, 0, 0};
}

std::vector<uint8_t> ScanBridge::scan(unsigned chain, const std::vector<uint8_t>& tdi) {
  if (retired_) throw std::runtime_error("native scan session retired");
  try {
    if (++scans_ > 128 || chain < 1 || chain > 3)
      throw std::runtime_error("invalid chain or exhausted scan budget");
    if (chain == 2) {
      if (awaiting_ || sequence_ == 0xffff || tdi.size() > 158 ||
          !valid_frame(tdi, tdi.size()) || tdi[4] != 0 || u16(tdi, 6) != sequence_ + 1 ||
          request_length(tdi[3]) != int(u16(tdi, 8)) || (!profile_ && tdi[3] != 1))
        throw std::runtime_error("invalid or overlapping USER2 request");
      ++sequence_;
      opcode_ = tdi[3];
      awaiting_ = true;
      ready_ = false;
    } else if (!zeros(tdi) || (chain == 1 && (!awaiting_ || !ready_ || tdi.size() != 70)) ||
               (chain == 3 && tdi.size() != 4)) {
      throw std::runtime_error("invalid USER1 or USER3 scan");
    }

    tap_.shift_ir(ir[chain]);
    auto scan = tap_.shift_dr(tdi, tdi.size() * 8);
    if (scan.bits != tdi.size() * 8 || scan.tdo.size() != tdi.size())
      throw std::runtime_error("short native scan");
    auto& reply = scan.tdo;
    if (chain == 3) {
      if ((reply[0] & ~3) || reply[1] || reply[2] || reply[3])
        throw std::runtime_error("USER3 transport fault");
      ready_ = (reply[0] & 2) != 0;
      if (ready_ && !awaiting_) throw std::runtime_error("unowned pending response");
    } else if (chain == 1) {
      const size_t payload = u16(reply, 8);
      const size_t size = 14 + payload;
      if (!valid_frame(reply, size) || reply[3] != (opcode_ | 0x80) ||
          u16(reply, 6) != sequence_ ||
          ((reply[4] != 1 || response_length(opcode_) != int(payload)) &&
           (reply[4] != 3 || payload != 2)) ||
          !std::all_of(reply.begin() + size, reply.end(), [](uint8_t b) { return b == 0; }))
        throw std::runtime_error("unexpected USER1 response frame");
      if (opcode_ == 1) {
        if (reply[4] != 1 || !std::equal(hello.begin(), hello.end(), reply.begin() + 10))
          throw std::runtime_error("wrong PHK mailbox profile");
        profile_ = true;
      }
      awaiting_ = false;
      ready_ = false;
    } else if (!zeros(reply)) {
      throw std::runtime_error("nonzero USER2 scan output");
    }
    return std::move(reply);
  } catch (...) {
    retired_ = true;
    throw;
  }
}
}
