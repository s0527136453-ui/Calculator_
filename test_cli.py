import os
import subprocess
import sys

CALC = os.path.join(os.path.dirname(__file__), "calculator.py")


def test_add_from_command_line():
    result = subprocess.run(
        [sys.executable, CALC, "add", "4", "5"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "9.0"