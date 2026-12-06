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

The native Windows stability hold and the old workload-specific Job Object receipt prevent reusing that receipt for NVCC. The approved SSH account also refused uploaded PowerShell file execution. Do not change execution policy. For the first native build result, use a newly admitted direct NVCC invocation from the existing x64 Visual Studio Native Tools environment. The compiler-only target is the pinned probe source:

```cmd
nvcc.exe -std=c++17 -arch=sm_120a -cubin fp8_tensor_probe.cu -o C:\Path\NewOutput\fp8-tensor-sm120a.cubin
```

Use the command inside the existing bounded Windows job after its owner binds the exact compiler, reviewed source package, output directory and fresh host admission. It does not execute the CUDA probe. The PowerShell installer fixture requires an approved execution context under the host's policy.

The portable release contract exercises pure version-pointer, tamper and preservation behavior. It independently calculates the exact three FP32 expected words for the staged SM120a E4M3 probe and checks the source manifest when provided. This complements the native PowerShell parser result. Neither establishes a native compiler, installer or GPU execution result.

```sh
SIDECAR_WINDOWS_COMPONENT_SOURCE=/path/to/staged-component-source python3 -B -m unittest windows_native.test_offline_release_contract -v
```

### One-shot direct-compiler receipt

The active newer Windows target is the RTX 5060. RTX 5080 is outside the owned test scope. The owner's current scope allows one CPU-only direct NVCC compile after a fresh boot, owner and thermal observation and approved launcher binding. AIDA64 is not required. GPU execution remains held.

`compile_receipt.py` validates the coordinator-side receipt structure. It does not launch a compiler or enforce Windows Job Object limits. The Windows launcher must independently verify a fresh receipt and the exact source/tool paths, create the compiler suspended, assign it, read limits back, then resume within the 120-second work budget and 8-second terminal cleanup. The intended limits are 6% whole-machine CPU, 2 GiB job commit, six active processes, kill-on-close, and a held canonical owner lock. The current restricted SSH account cannot supply a verified native boot identity or live CPU Package temperature and has no approved direct-NVCC Job Object launcher. Use the owner-approved Native Tools terminal and the reviewed bounded launcher; do not run NVCC outside those bounds.
