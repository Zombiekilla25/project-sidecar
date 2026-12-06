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
