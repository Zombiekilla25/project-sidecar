PYTHON ?= python3
CXX ?= g++
CXXFLAGS ?= -O2
BUILD ?= build
LEGACY = ../phk1_raw_bscan
FTDI_CFLAGS ?= $(shell pkg-config --cflags libftdi1 libusb-1.0)
FTDI_LIBS ?= $(shell pkg-config --libs libftdi1 libusb-1.0)
CXXBASE = $(CXX) -std=c++17 -Wall -Wextra -Werror $(CXXFLAGS)
RTL = rtl/phk2_async_fifo.sv rtl/phk2_protocol_decoder.sv rtl/phk2_protocol_response_encoder.sv \
      rtl/phk2_blake3_keyed_block_seq.sv rtl/fk33_v3_digest_canary.sv rtl/phk2_v3_mailbox.sv \
      rtl/phk2_v3_scan_bridge.sv rtl/phk2_fk33_v3_top.sv
.PHONY: offline bridge identify test native-test
offline: test
	$(PYTHON) -B cli.py offline $(BUILD)/native.vvp $(BUILD)/offline-result

test: $(BUILD)/mpsse-test $(BUILD)/scan-test $(BUILD)/native.vvp
	$(BUILD)/mpsse-test
	$(BUILD)/scan-test
	$(PYTHON) -B -m unittest -v test_backend.py

bridge: $(BUILD)/fk33-user-bridge

identify: $(BUILD)/raw-jtag-identify

native-test: $(BUILD)/usb-lifetime-mock
	$(BUILD)/usb-lifetime-mock

$(BUILD):
	mkdir -p $@

$(BUILD)/mpsse-test: $(LEGACY)/mpsse_backend.cpp $(LEGACY)/test_mpsse_backend.cpp $(LEGACY)/mpsse_backend.hpp | $(BUILD)
	$(CXXBASE) $(filter %.cpp,$^) -o $@

$(BUILD)/scan-test: $(LEGACY)/mpsse_backend.cpp $(LEGACY)/mpsse_backend.hpp scan_bridge.cpp scan_bridge.hpp test_scan_bridge.cpp | $(BUILD)
	$(CXXBASE) $(filter %.cpp,$^) -o $@

$(BUILD)/fk33-user-bridge: $(LEGACY)/mpsse_backend.cpp $(LEGACY)/libftdi_io.cpp $(LEGACY)/usb_selection.cpp \
                        $(LEGACY)/libftdi_io.hpp $(LEGACY)/mpsse_backend.hpp $(LEGACY)/usb_selection.hpp \
                        $(LEGACY)/usb_identity.hpp bridge_main.cpp scan_bridge.cpp scan_bridge.hpp | $(BUILD)
	$(CXXBASE) $(FTDI_CFLAGS) $(filter %.cpp,$^) $(FTDI_LIBS) -o $@

$(BUILD)/usb-lifetime-mock: $(LEGACY)/libftdi_io.cpp $(LEGACY)/usb_selection.cpp $(LEGACY)/test_ftdi_context_lifetime.cpp \
                            $(LEGACY)/libftdi_io.hpp $(LEGACY)/mpsse_backend.hpp $(LEGACY)/usb_selection.hpp \
                            $(LEGACY)/usb_identity.hpp | $(BUILD)
	$(CXXBASE) $(FTDI_CFLAGS) $(filter %.cpp,$^) -o $@

$(BUILD)/raw-jtag-identify: $(LEGACY)/mpsse_backend.cpp $(LEGACY)/libftdi_io.cpp $(LEGACY)/usb_selection.cpp \
                           $(LEGACY)/libftdi_io.hpp $(LEGACY)/mpsse_backend.hpp $(LEGACY)/usb_selection.hpp \
                           $(LEGACY)/usb_identity.hpp $(LEGACY)/identify_only.cpp | $(BUILD)
	$(CXXBASE) $(FTDI_CFLAGS) $(filter %.cpp,$^) $(FTDI_LIBS) -o $@

$(BUILD)/native.vvp: $(RTL) tb_native.sv | $(BUILD)
	iverilog -g2012 -DPHK2_SIM -s tb_native -o $@ $^
