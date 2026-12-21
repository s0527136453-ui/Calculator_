import subprocess
import sys

def test_add_from_comnand_line():
    result=subprocess.run(
        [sys.executable,"calculator.py", "add", "4", "5"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == "9.0"