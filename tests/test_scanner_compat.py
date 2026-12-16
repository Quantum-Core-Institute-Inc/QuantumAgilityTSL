import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


class ScannerCompatibilityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.runtime = Path(self.tmp.name)
        for name in ("scanner.py", "scanner_v01.py", "sni.py", "boundedproc.py"):
            shutil.copy(ROOT / name, self.runtime / name)

    def test_imports_without_package_directory(self):
        result = subprocess.run(
            [sys.executable, "-E", "-c",
             "from scanner import VERSION, GROUPS, probe, tls_scan, ssh_scan, main"],
            cwd=self.runtime, capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_script_produces_host_report_without_package_directory(self):
        result = subprocess.run(
            [sys.executable, "-E", str(self.runtime / "scanner.py"), "host"],
            cwd=self.runtime, capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["mode"], "host")
        self.assertEqual(report["execution_context"], "standalone")
        self.assertIn("openssl", report["result"])


if __name__ == "__main__":
    unittest.main()
