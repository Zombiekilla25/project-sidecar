"""The stage child dies on abrupt supervisor exit, even outside normal teardown."""
import asyncio
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import unittest


class ParentExit(unittest.TestCase):
    def test_parent_sigkill_during_request(self):
        if not sys.platform.startswith('linux'):
            self.skipTest('Linux parent-death fence')
        with tempfile.TemporaryDirectory() as tmp:
            pidfile = Path(tmp) / 'child.pid'
            child = Path(tmp) / 'child.py'
            child.write_text("from pathlib import Path\nimport os,sys,time\n"
                             "Path(sys.argv[1]).write_text(str(os.getpid()))\ntime.sleep(15)\n")
            parent = """
import asyncio,sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from proof_queue import Stage,call_stage,digest
p=Path(sys.argv[2])
stage=Stage(sys.executable,str(p),digest(p.read_bytes()),'unused',(sys.argv[3],))
asyncio.run(call_stage(stage,{},2))
"""
            proc = subprocess.Popen([sys.executable, '-IBS', '-c', parent,
                                     str(Path(__file__).resolve().parent), str(child), str(pidfile)])
            try:
                end = time.monotonic()+4
                while (not pidfile.exists() or not pidfile.read_text()) and time.monotonic()<end:
                    time.sleep(.01)
                pid = int(pidfile.read_text())
                proc.kill()
                proc.wait(timeout=2)
                status = Path(f'/proc/{pid}/stat')
                end = time.monotonic()+2
                while time.monotonic()<end:
                    try: state = status.read_text().rsplit(')',1)[1].split()[0]
                    except FileNotFoundError: return
                    if state=='Z': return
                    time.sleep(.01)
                self.fail('stage remained runnable after its supervisor died')
            finally:
                if proc.poll() is None:
                    proc.kill()
                    proc.wait(timeout=2)
