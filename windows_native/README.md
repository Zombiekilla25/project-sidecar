# Windows native support — development scaffold

This directory is an isolated post-beta workstream. It is not included in the
frozen Linux candidate and does not claim Windows mining qualification.

`preflight.py` performs a bounded, read-only NVIDIA inventory using the exact
`nvidia-smi` CSV query in the source. `IDLE` and `BUSY` are observations only;
the JSON field `allocation_authorized` is always false. Missing, malformed,
stale-by-timeout, or non-finite telemetry yields `UNKNOWN`. The command does
not install software, change drivers, alter power or thermal settings, create
leases, or start workloads.

Run the portable parser tests with:

```powershell
py -3.12 -m unittest windows_native.test_preflight
```

Windows device identity, Python/native dependency compatibility, installer,
configuration, rollback, clean removal, GPU arithmetic, proving, and sustained
mining remain unqualified. Each requires a separately admitted Windows host
and exact artifact. Do not add this scaffold to the beta package until those
gates and a separate release decision are complete.

## Native component and source installer development

This checkout adds a source-package lifecycle. It does not launch a native mining process. Use this against an explicitly reviewed extracted source package whose manifest digest you obtained independently. A matching hash pins the content. Production publisher signature verification remains a release gate.

```powershell
.\windows_native\Get-NativeBuildInventory.ps1
.\windows_native\Install-SidecarSource.ps1 -Action Check -Package C:\Path\StagedSource -ManifestSha256 <MANIFEST_SHA256>
.\windows_native\Install-SidecarSource.ps1 -Action Install -Package C:\Path\StagedSource -ManifestSha256 <MANIFEST_SHA256>
.\windows_native\Install-SidecarSource.ps1 -Action Status
.\windows_native\Install-SidecarSource.ps1 -Action Rollback
.\windows_native\Install-SidecarSource.ps1 -Action Uninstall -ConfirmUninstall
```

Install verifies the manifest and exact file set, stages under the per-user LocalAppData directory, and sets an active version pointer. Install can stage a newer version and retain the previous version for rollback. Uninstall removes the tracked active and previous source payloads while preserving unrelated user files. The offline fixture covers both versions, tampering, rollback and removal. Production setup, start, stop and logs depend on a source-matched native worker and runtime and remain unimplemented.

From an authorized x64 Visual Studio Developer PowerShell, the native component builder consumes the same pinned package and invokes NVCC with the selected architecture. Use a fresh output directory:

```powershell
.\windows_native\Build-NativeCudaComponents.ps1 -Architecture sm120 -PinnedSourceDirectory C:\Path\StagedSource -ManifestSha256 <MANIFEST_SHA256> -OutputDirectory C:\Path\NewBuild
```

The RTX 5060 host inventory found 8,151 MiB reported VRAM, compute capability 12.0, driver 621.47, NVCC 13.5.37 with `sm_120` listed, Visual Studio `cl.exe` and `link.exe` after developer environment setup, SDK headers 10.0.26100.0, and Rust/Cargo 1.100.1 for x86_64-pc-windows-msvc. The build is 26300 and reports display version 26H2. The SSH session found no native Python launcher or Python executable. Five scripts parsed under the native PowerShell 5.1 parser. The installer lifecycle fixture was refused by Windows script execution policy before any fixture ran, so no lifecycle pass is claimed. The next step is an admitted Windows session that can execute the reviewed scripts under existing policy, and a compatible x64 Python 3.12 environment for the CPU proof ABI. No compiler or GPU workload was started.

### Compile-only admission and portable cross-check

The native Windows stability hold and the old workload-specific Job Object receipt prevent reusing that receipt for NVCC. The PowerShell installer fixture still requires an approved execution context under the host policy. Use the separate direct compiler dispatcher below for the single compile-only scope.

The portable release contract exercises pure version-pointer, tamper and preservation behavior. It independently calculates the exact three FP32 expected words for the staged SM120a E4M3 probe and checks the source manifest when provided. This complements the native PowerShell parser result. Neither establishes a native compiler, installer or GPU execution result.

```sh
SIDECAR_WINDOWS_COMPONENT_SOURCE=/path/to/staged-component-source python3 -B -m unittest windows_native.test_offline_release_contract -v
```

### One-shot direct-compiler receipt

The RTX 5060 is the newer Windows target. The limited maintenance scope allows one CPU-only SM120a cubin build. GPU execution remains held.

The dispatcher consumes a fresh exact allocation in an owner-approved x64 Visual Studio Native Tools command prompt with an approved x64 Python 3.12 executable:

```cmd
"<PINNED_PYTHON_EXE>" -E -s -B "<PINNED_CHECKOUT>\windows_native\launch_compile_only.py" "<ABS_RECEIPT_JSON>" "<RECEIPT_SHA256>"
```

Use an independently reviewed copy of all five runtime files and the sealed probe source. The receipt binds the existing schema, fixed argv with the project-required `-DSIDECAR_SM=120` after `-std=c++17`, and these dispatcher fields:

| Field | Required value |
| --- | --- |
| `dispatch` | `direct-nvcc-job-v1` |
| `restricted_launcher` | Absolute approved Python executable and SHA-256 |
| `launcher_bundle_sha256` | SHA-256 of the canonical ASCII JSON map of the five filenames in `BUNDLE` to their SHA-256 digests, sorted keys and separators `(",", ":")` |
| `boot_epoch_unix` | Fresh, independently observed boot epoch in integer Unix seconds |
| `cpu_feed_reader` | Supported CPU Package ACL-checking reader at its existing path and exact SHA-256 |
| `sdk_environment_sha256` | SHA-256 of the canonical ASCII JSON for the reviewed `INCLUDE`, `LIB` and `LIBPATH` values, using the same serialization |
| `owner_lock_sha256` | SHA-256 of the existing canonical host-exclusion lock content |

The dispatcher holds the existing Windows byte-range exclusion lock, creates a durable one-use claim, pins the compiler and source, and assigns NVCC suspended. It verifies the Job Object before resume. The ceiling is 6% machine CPU, 2 GiB job and per-process commit, six active processes, 120 seconds of work and eight seconds to reap. Read-only boot, memory and CPU Package checks remain in force. The command targets a new cubin beneath the owner's temporary directory and records an exact terminal and output digest only after the job drains and the output passes CUDA ELF64 container validation. Job Object limits provide process and resource containment. Compile-only scope comes from the fixed reviewed command and source. The launcher never loads or executes the cubin.

Live execution requires the already approved CPU Package publisher to be available through its retained ACL-checking reader and emitting advancing samples. The owner must provide that feed, an accessible pinned interpreter and a current boot and exclusive-ownership record before the coordinator issues the fresh receipt. The retained native fixture and its scope are unchanged. The new launcher has portable orchestration tests, with native Job Object and compiler execution pending on the target.
