# FK33 native Pearl V3 backend

This checkout contains a dense V3 CPU producer, PlainProof builder and verifier for a complete 4×8 tile with K=2048 and rank 128. The producer commits the signed INT7 matrices, applies the salted V3 noise derivation, computes the transcript, and retains the witness. The backend calls the same `PhkMailbox` through either the Icarus USER model or the dedicated LibFtdiIo/MpsseTap helper. A verified hit emits a compressed V5.3-style `mining.submit` draft. The program has no pool connection or submit API.

## Fresh checkout

The offline test uses GNU Make, a C++17 compiler, Icarus Verilog/VVP, and CPython 3.12 on Linux x86_64. Install the pinned BLAKE3 wheel into an isolated environment before the offline run. With the wheel already in a local wheelhouse, use `pip install --no-index --find-links /path/to/wheelhouse --require-hashes --no-deps -r tools/fk33_backend/requirements.txt`. The tests themselves never access the network or USB.

```sh
python3.12 -m venv .venv
.venv/bin/pip install --require-hashes --no-deps -r tools/fk33_backend/requirements.txt
make -C tools/fk33_backend offline PYTHON="$PWD/.venv/bin/python" BUILD="$(mktemp -d)"
```

The synthetic inputs are generated from labels in `producer.py`. The test has one miss at the synthetic header's difficulty and one hit at a deliberately easy share target. It checks the full keyed digest, both complete Merkle commitments, proof bytes, and decoded submission bytes. The qualification also round-trips the resulting proof through the retained stock Pearl binding and the wire through the retained V5.3 parser. Neither older dependency is needed for the fresh-checkout smoke.

## Native build and scope

The helper is a normal Linux C++ executable. Install `pkg-config`, `libftdi1-dev`, and `libusb-1.0-0-dev` through the distribution package manager. Ubuntu 24.04 qualification used libftdi1 1.5-6build5 and libusb 1.0.27-1.

```sh
make -C tools/fk33_backend bridge identify native-test
```

The existing identify-only source continues to select IDCODE as its only instruction. The common MPSSE byte reader now decodes sub-byte samples from the high bits, including the final sample clocked with TMS. An offline I/O fixture checks the resulting bit order. [OpenOCD MPSSE read packing](https://github.com/openocd-org/openocd/blob/eda6152ee2ebcb9260ac08222cca48bfa235a4c9e/src/jtag/drivers/mpsse.c#L523)

A separately issued one-use custody receipt must bind the physical USB path, exact serial and IDCODE, job digest and generation, helper binary digest, verified resident candidate and verified restore digests, owner, and start/end window. The operator supplies its SHA-256 over the established authenticated route. The wrapper opens the private receipt and the exact executable by descriptor, holds an exclusive receipt lock, and records use before opening FTDI. The helper is launched only by operations under that scope. A receipt does not inspect or verify a currently resident image. The issuer has to establish that identity independently.

```sh
.venv/bin/python -B tools/fk33_backend/cli.py native /path/to/fk33-user-bridge \
  /private/one-use/RECEIPT.json /path/to/producer-job.json /path/to/new-output RECEIPT_SHA256
```

The static job export carries six fields. `header_hex` is the 76-byte incomplete header, `base_target_hex` is the unadjusted 256-bit share target in numeric hex, `job_id` binds the draft, `a_hex` encodes four row-major 2,048-byte input rows, `bt_hex` encodes eight rows of transposed B of the same width, and `generation` is a positive integer. The producer supports exactly that dense geometry. It applies the rank-penalty factor and refuses overflowing bounds. A caller must retain ownership of that job through the operation. The backend emits a local draft even for a physical hit. Any future live submission needs its own current-job and one-use send ledger.

The helper verifies the selected XCVU33P IDCODE before any USER access. It reads descriptors only at the pinned path, will not detach a kernel driver, and caps the session at 25 seconds, 128 scans and 100 kHz TCK. USER2 permits only exact-length version-1 CRC frames for HELLO, OPEN, PUT, TAKE and CANCEL. USER3 is a four-byte status scan. After a complete-slot indication, USER1 shifts exactly 70 bytes and requires a matching frame sequence, opcode, payload length, CRC and zero tail. On any transport fault, the session is retired. The host may poll a new TAKE frame only after an explicit matching NOT_READY result. It never retries a mutation with an uncertain outcome.

No ES1 bitstream, vendor tool, or hardware throughput evidence is part of this change. The modeled native top still needs vendor primitive and CDC/timing qualification. Physical work needs the supported ES1 catalog and entitlement, accepted candidate, verified workload restoration, and exclusive card custody.

## Source identity

The test top, protocol decoder/encoder, FIFO, PLL shell and digest core come from the retained PHK native source `0f47e4f03b625f602bf8598331e9ee0b9346195d`. `RTL_INPUTS.sha256` pins their copied bytes. The fresh-checkout producer implements the dense V3 formulas from Pearl v1.5.8 `3db05e0de0ca90c3a043abd927b968cf53bcd4c8` and upstream master `c205b5e5737f4ba5a82b37464a9b46d1860519a9`. The official stock verifier in the independent replay used the retained public-source build at `f7fe16c83dd89a91cb957e3a3644e232ecd7da2a` with extension SHA-256 `ead30eef60c893ebc2433973581f533059403641aaafe364deb86d1811af4d38`. The proof case is synthetic and contains no historic mining job or account data. [Exact upstream dense miner](https://github.com/pearl-research-labs/pearl/blob/c205b5e5737f4ba5a82b37464a9b46d1860519a9/zk-pow/src/v2/mine.rs)
