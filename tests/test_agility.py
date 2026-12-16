import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class AgilityCompatibilityTests(unittest.TestCase):
    def test_import_in_checkout_and_src_layouts(self):
        for src_first in (False, True):
            with self.subTest(src_first=src_first):
                code = (
                    "import sys; "
                    + (f"sys.path.insert(0, {str(ROOT / 'src')!r}); " if src_first else "")
                    + "from agility import SCHEMA, multi_dimensional; "
                    + "assert SCHEMA == 'qa-agility-0.1'; "
                    + "assert multi_dimensional({})['coverage_percent'] == 0"
                )
                subprocess.run([sys.executable, "-c", code], cwd=ROOT, check=True)
