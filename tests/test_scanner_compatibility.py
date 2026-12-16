import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


class ScannerCompatibilityTests(unittest.TestCase):
    def test_import_from_checkout_and_image_layout(self):
        with tempfile.TemporaryDirectory() as directory:
            image = Path(directory)
            for name in ("scanner.py", "scanner_v01.py", "sni.py", "boundedproc.py"):
                shutil.copy(ROOT / name, image / name)

            for cwd, pythonpath in ((ROOT, str(ROOT / "src")), (image, "")):
                with self.subTest(cwd=cwd):
                    env = {**os.environ, "PYTHONPATH": pythonpath}
                    result = subprocess.run(
                        [sys.executable, "-c",
                         "from scanner import VERSION, GROUPS, tls_scan, ssh_scan"],
                        cwd=cwd, env=env, capture_output=True, text=True,
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
