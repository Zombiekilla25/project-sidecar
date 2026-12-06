import hashlib
import json
import unittest
from windows_native import compile_receipt as c


def fixture():
    pin='a'*64
    nvcc=r'C:\CUDA\bin\nvcc.exe'
    cl=r'C:\VS\bin\cl.exe'
    out=r'C:\Users\operator\Temp\new-build\fp8-tensor-sm120a.cubin'
    result=dict(schema=c.SCHEMA,status='RELEASED_ONE_SHOT',host='5060_TEST',issuer='LEFT',dispatcher='MIDDLE',
                allocation_id='1'*32,limits=c.LIMITS,not_before_unix=100,latest_start_unix=120,hard_end_unix=248,
                restricted_launcher={'path':r'C:\Sidecar\VerifiedJob.exe','sha256':pin},
                nvcc={'path':nvcc,'sha256':pin},cl={'path':cl,'sha256':pin},
                link={'path':r'C:\VS\bin\link.exe','sha256':pin},
                staging_root=r'C:\Sidecar\Stage',output_file=out,
                owner_lock_path=r'C:\Sidecar\owner.lock',
                argv=[nvcc,'--compiler-bindir',r'C:\VS\bin',*c.ARGS[:-1],out])
    result.update({f:False for f in c.FORBIDDEN})
    result.update({f:pin for f in (
        'boot_evidence_sha256','owner_snapshot_sha256','thermal_evidence_sha256',
        'workspace_source_manifest_sha256','kernel_sha256','include_sha256','launcher_review_sha256')})
    return result


def verify(r, now=101):
    raw=json.dumps(r).encode()
    return c.validate(raw,hashlib.sha256(raw).hexdigest(),now)


class ReceiptTests(unittest.TestCase):
    def test_exact_compile(self):
        self.assertEqual(verify(fixture())['argv'][4],'-arch=sm_120a')

    def test_direct_compile_requires_normal_project_target_define(self):
        row = fixture()
        pin = "a" * 64
        row.update(dispatch=c.DIRECT_DISPATCH, launcher_bundle_sha256=pin,
                   sdk_environment_sha256=pin, owner_lock_sha256=pin,
                   boot_epoch_unix=90, cpu_feed_reader={
                       "path": r"C:\Sidecar\CpuFeed.exe", "sha256": pin,
                   })
        with self.assertRaisesRegex(ValueError, "command differs"):
            verify(row)
        row["argv"].insert(4, "-DSIDECAR_SM=120")
        self.assertEqual(verify(row)["argv"][4], "-DSIDECAR_SM=120")
        with self.assertRaisesRegex(ValueError, "same-boot anchor"):
            verify(row | {"boot_epoch_unix": False})

    def test_scope(self):
        for key in c.FORBIDDEN:
            with self.assertRaisesRegex(ValueError,'unapproved'):
                verify(fixture()|{key:True})

    def test_wrong_command_and_stale(self):
        row=fixture()
        row['argv'][4]='-arch=sm_120'
        with self.assertRaisesRegex(ValueError,'command differs'):
            verify(row)
        with self.assertRaisesRegex(ValueError,'stale'):
            verify(fixture(),121)

    def test_missing_monitor_evidence_or_enforcement(self):
        with self.assertRaisesRegex(ValueError,'thermal'):
            verify(fixture()|{'thermal_evidence_sha256':''})
        with self.assertRaisesRegex(ValueError,'job limits'):
            verify(fixture()|{'limits':c.LIMITS|{'kill_on_job_close':False}})


if __name__=='__main__':
    unittest.main()
