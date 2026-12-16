import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_assessment import report


ROOT = Path(__file__).resolve().parents[1]


class AssessmentCompatibilityTests(unittest.TestCase):
    def run_python(self, args, cwd):
        env = os.environ.copy()
        env.pop("PYTHONPATH", None)
        return subprocess.run(
            [sys.executable, "-E", *args],
            cwd=cwd,
            env=env,
            text=True,
            capture_output=True,
        )

    def test_checkout_shim_imports(self):
        result = self.run_python(
            ["-c", "from agility import multi_dimensional; from assessment import assess"],
            ROOT,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_checkout_script_and_package_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.json"
            path.write_text(json.dumps(report("tls")))
            for args in (["assessment.py", str(path)],
                         ["-m", "quantumagility.assessment", str(path)]):
                with self.subTest(args=args):
                    result = self.run_python(args, ROOT)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(json.loads(result.stdout)["target"], "localhost")

    def test_isolated_package_cli_and_strict_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            shutil.copytree(ROOT / "src" / "quantumagility", directory / "quantumagility")
            path = directory / "report.json"
            path.write_text(json.dumps(report("tls")))
            args = ["-m", "quantumagility.assessment", str(path)]
            result = self.run_python(args, directory)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["target"], "localhost")

            path.write_text('{"version":"0.2.0","version":"0.2.0"}')
            result = self.run_python(args, directory)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("duplicate JSON key", result.stderr)

    def test_packaged_strict_json_matches_standalone(self):
        self.assertEqual(
            (ROOT / "strict_json.py").read_bytes(),
            (ROOT / "src" / "quantumagility" / "strict_json.py").read_bytes(),
        )
