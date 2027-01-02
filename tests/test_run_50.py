"""Run the stand-in cell in a scratch directory so even a regression is harmless."""
import csv
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class HarnessOutputTests(unittest.TestCase):
    def test_reruns_keep_the_snapshot_and_each_other(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            harness = Path(tmp) / "run_50.py"
            shutil.copyfile(root / "tests/run_50.py", harness)
            snapshot = Path(tmp) / "results.csv"
            snapshot.write_bytes(b"original baseline\n")
            saved = {}
            for _ in range(2):
                result = subprocess.run([sys.executable, str(harness), str(root)], cwd=tmp,
                                        check=True, stdout=subprocess.PIPE, text=True, timeout=60)
                self.assertEqual(snapshot.read_bytes(), b"original baseline\n")
                for path, content in saved.items():
                    self.assertEqual(path.read_bytes(), content)
                new = set(Path(tmp).glob("results-*.csv")) - saved.keys()
                self.assertEqual(len(new), 1)
                path = new.pop()
                self.assertIn(path.name, result.stdout)
                with path.open(newline="") as stream:
                    self.assertEqual(len(list(csv.DictReader(stream))), 150)
                saved[path] = path.read_bytes()
