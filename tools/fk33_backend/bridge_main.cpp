#include "scan_bridge.hpp"
#include "../phk1_raw_bscan/libftdi_io.hpp"

#include <charconv>
#include <iomanip>
#include <iostream>
#include <regex>
#include <string_view>
#include <sys/file.h>
#include <sys/stat.h>
#include <unistd.h>

namespace {
unsigned number(std::string_view text, int base) {
  unsigned n = 0;
  auto result = std::from_chars(text.begin(), text.end(), n, base);
  if (result.ec != std::errc{} || result.ptr != text.end())
    throw std::runtime_error("invalid numeric input");
  return n;
}

void require_lease_fd(int fd) {
  struct stat st{};
  if (fd < 3 || fstat(fd, &st) != 0 || !S_ISREG(st.st_mode) || st.st_nlink != 1 ||
      st.st_uid != geteuid() || (st.st_mode & 077) || flock(fd, LOCK_EX | LOCK_NB) != 0)
    throw std::runtime_error("missing exclusive native custody descriptor");
}

std::string line() {
  std::string value;
  for (int c = std::cin.get(); c != '\n'; c = std::cin.get()) {
    if (c == EOF || value.size() >= 320)
      throw std::runtime_error("incomplete or oversized bridge command");
    value.push_back(char(c));
  }
  return value;
}
}

int main(int argc, char** argv) {
  // Covers USB enumeration, all reads/writes and stdin waits. Process death
  // closes the USB FD. The host treats that as uncertain and never retries.
  alarm(25);
  try {
    if (argc != 5 || !std::regex_match(argv[1], std::regex("1533[0-9]{8}")) ||
        !std::regex_match(argv[2], std::regex("[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*){0,6}")))
      throw std::runtime_error("native bridge requires exact FK serial, USB path, IDCODE and custody fd");
    const uint32_t wanted = number(argv[3], 16);
    if ((wanted & 0x0fffffff) != 0x04b69093)
      throw std::runtime_error("expected IDCODE is not an FK33-class XCVU33P");
    require_lease_fd(number(argv[4], 10));
    sidecar::jtag::UsbIdentity identity{0x0403, 0x6010, argv[1], argv[2], "Xilinx", "SQRL FK", "A"};
    sidecar::jtag::LibFtdiIo io(identity, {}, sidecar::jtag::UsbAccess::ExactNoDetach);
    sidecar::jtag::MpsseTap tap(io);
    tap.synchronize_and_configure(100'000);
    if (tap.read_single_vu33p_idcode() != wanted) throw std::runtime_error("exact IDCODE mismatch");
    tap.clock_idle(64);
    sidecar::fk33::ScanBridge bridge(tap);
    std::cout << "READY\n" << std::flush;
    unsigned scans = 0;
    for (;;) {
      const auto cmd = line();
      if (cmd == "DONE") break;
      if (cmd.size() < 4 || cmd[1] != ' ' || cmd.size() % 2)
        throw std::runtime_error("bridge command format");
      const unsigned chain = number(std::string_view(cmd).substr(0, 1), 10);
      if (chain < 1 || chain > 3) throw std::runtime_error("bridge chain refused");
      std::vector<uint8_t> data;
      for (size_t i = 2; i < cmd.size(); i += 2)
        data.push_back(uint8_t(number(std::string_view(cmd).substr(i, 2), 16)));
      const auto reply = bridge.scan(chain, data);
      ++scans;
      std::cout << "SCAN ";
      for (auto byte : reply) std::cout << std::hex << std::setw(2) << std::setfill('0') << unsigned(byte);
      std::cout << '\n' << std::flush;
    }
    if (io.close_checked() < 0) throw std::runtime_error("native USB close failed");
    std::cout << "CLOSED " << std::dec << scans << '\n' << std::flush;
    return 0;
  } catch (const std::exception& error) {
    std::cerr << "NATIVE_BRIDGE_REFUSED: " << error.what() << '\n';
    return 2;
  }
}
