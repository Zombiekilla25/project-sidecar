# Linux beta: clean-user build reproducibility diagnosis

**Work date:** December 5, 2026 (America/New_York).  
**Record published:** December 5 EST / December 6 UTC.  
**Evidence cutoff:** December 5, 23:52 UTC / 6:52 PM EST.  
**Release status:** Qualification remains open; no public miner download is available.

## Completed result

The corrected diagnostic runner completed a clean-user build capture. Its focused import preflight passed 7/7, and the corrected receipt inventory and both evidence manifests verified. The build deliberately ended with exit code 1 at the existing output-profile comparison, after preserving the outputs.

This is a completed diagnostic capture. It is not a release qualification pass.

The resident worker, LUT search program and stock verifier differed from the qualified output profile. The CPU and CUDA reference programs were byte-identical to the qualified pair.

Comparison of the Rust executables found differences in loadable bytes and Cargo dependency-directory strings embedded in loadable read-only data. Earlier reproducibility builds used different source/build roots but the same Cargo home. The clean-user build used a different Cargo directory.

The capture therefore establishes a reproducible clean-Cargo-home mismatch and a concrete path-dependence mechanism. It does not yet prove that path remapping alone resolves every output difference.

## Correction and qualification still required

1. Apply the smallest canonical Cargo-path remapping change in a versioned successor.
2. Compare the required outputs from targeted builds using different Cargo directories; inspect any remaining differences.
3. Qualify the corrected package through the real fresh-user installer and affected lifecycle paths.
4. Review the exact successor and the applicability of earlier correctness, private Testnet2 and recovery evidence.
5. Confirm the final package's applicable notices, release metadata, signing and publication requirements.

The existing signed candidate was preserved during diagnosis. Its profile was not changed to accept the mismatching outputs. Previous candidate results retain their original scope; this record does not reopen already satisfied requirements or claim that they automatically transfer to the successor.

## Release scope

The planned initial beta remains Ubuntu 24.04 x86-64, individually qualified NVIDIA RTX 30-series GPU mining, and CPU-assisted proving. Standalone CPU-only mining and additional platforms are separate work.

The other five open milestones cover performance optimization, independent public-pool compatibility, distributed proving, native Windows support and FPGA acceleration. They are not additional prerequisites for the initial Linux beta.

## Public tracking

- [Linux beta milestone #15](https://github.com/Zombiekilla25/project-sidecar/issues/15)
- [Current homepage](../../README.md)
- [Previous homepage and dated engineering results](../milestones/2026-12-04-readme-history.md)
- [Logging and evidence policy](../logging.md)

This is a sanitized summary of the retained execution report. Private runtime traces, machine identities, local paths and signing material are not part of this public record.
