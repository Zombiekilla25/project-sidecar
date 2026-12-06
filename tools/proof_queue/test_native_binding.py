import _bz2
import bz2
import os
from pathlib import Path
import tempfile
import unittest

from native_worker import load_extension
from proof_queue import Stage, digest


class NativeBindings(unittest.TestCase):
    def test_script_snapshot_survives_path_replacement_and_refuses_writes(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'stage.py'
            original = b'print("reviewed")\n'
            path.write_bytes(original)
            stage = Stage('/usr/bin/python3', str(path), digest(original), 'fixture')
            with stage.command() as (fd, argv):
                path.write_bytes(b'print("different")\n')
                self.assertEqual(Path(argv[2]).read_bytes(), original)
                with self.assertRaises(PermissionError):
                    os.pwrite(fd, b'x', 0)
            with self.assertRaises(ValueError), stage.command():
                pass

    def test_extension_loaded_from_sealed_image(self):
        source = Path(_bz2.__file__).resolve()
        lib = load_extension('_bz2', str(source), digest(source.read_bytes()))
        self.assertEqual(lib.BZ2Decompressor().decompress(bz2.compress(b'worker')), b'worker')
        self.assertTrue(lib.__file__.startswith('/proc/self/fd/'))
        with self.assertRaises(PermissionError), open(lib.__file__, 'wb'):
            pass
        with self.assertRaises(ValueError):
            load_extension('_bz2', str(source), '0' * 64)
