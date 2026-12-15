"""Automated semantic conformance checks for the RFC-0153 draft fixtures."""
import subprocess
import sys
from pathlib import Path
import unittest


class TopologyCommissioningConformanceTests(unittest.TestCase):
    def test_valid_and_invalid_examples(self):
        root = Path(__file__).resolve().parents[1]
        script = root / "conformance" / "topology-commissioning" / "validate.py"
        result = subprocess.run(
            [sys.executable, str(script)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertIn("1 valid, 2 rejected", result.stdout)


if __name__ == "__main__":
    unittest.main()
