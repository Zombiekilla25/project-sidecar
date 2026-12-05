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
