#pragma once
#include "../phk1_raw_bscan/mpsse_backend.hpp"

namespace sidecar::fk33 {
class ScanBridge {
 public:
  explicit ScanBridge(jtag::MpsseTap& tap) : tap_(tap) {}
  std::vector<uint8_t> scan(unsigned chain, const std::vector<uint8_t>& tdi);

 private:
  jtag::MpsseTap& tap_;
  unsigned scans_ = 0;
  unsigned sequence_ = 0;
  uint8_t opcode_ = 0;
  bool awaiting_ = false;
  bool ready_ = false;
  bool profile_ = false;
  bool retired_ = false;
};
}
