"""
verify.py — Checkpoint 1 verification script.

Usage:
    python verify.py path/to/dupfinder.py

Creates a temporary directory with 2 identical files and 1 unique file,
runs the learner's script against it, and checks that both duplicate
filenames appear in stdout.
"""

import subprocess
import sys
import tempfile
from pathlib import Path


def run_check(label: str, passed: bool, message: str) -> bool:
    status = "PASS" if passed else "FAIL"
    print(f"  [{status}] {label}")
    if not passed:
        print(f"         {message}")
    return passed


def main():
    if len(sys.argv) < 2:
        print("Usage: python verify.py path/to/dupfinder.py")
        sys.exit(1)

    script_path = Path(sys.argv[1]).resolve()
    if not script_path.exists():
        print(f"Error: script not found: {script_path}")
        sys.exit(1)

    print(f"Verifying: {script_path}")
    print("Checkpoint 1 — It runs\n")

    all_passed = True

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)

        # Two identical files (duplicates) and one unique file
        file_a = tmp_dir / "alpha.txt"
        file_b = tmp_dir / "beta.txt"
        file_c = tmp_dir / "gamma.txt"

        file_a.write_text("hello duplicate world")
        file_b.write_text("hello duplicate world")
        file_c.write_text("i am completely unique")

        # Run the learner's script
        result = subprocess.run(
            [sys.executable, str(script_path), str(tmp_dir)],
            capture_output=True,
            text=True,
        )

        stdout = result.stdout
        stderr = result.stderr

        # Check 1: script exited without crashing
        ok = run_check(
            "Script exits with return code 0",
            result.returncode == 0,
            f"Return code was {result.returncode}. stderr: {stderr.strip()!r}",
        )
        all_passed = all_passed and ok

        # Check 2: both duplicate filenames appear in output
        has_alpha = "alpha.txt" in stdout
        ok = run_check(
            "Output contains 'alpha.txt'",
            has_alpha,
            f"'alpha.txt' not found in stdout.\nStdout was:\n{stdout}",
        )
        all_passed = all_passed and ok

        has_beta = "beta.txt" in stdout
        ok = run_check(
            "Output contains 'beta.txt'",
            has_beta,
            f"'beta.txt' not found in stdout.\nStdout was:\n{stdout}",
        )
        all_passed = all_passed and ok

        # Check 3: a hash-like string (64 hex chars) appears in the output
        import re
        has_hash = bool(re.search(r"[0-9a-f]{16,}", stdout))
        ok = run_check(
            "Output contains at least one hash (16+ hex chars)",
            has_hash,
            f"No hash-like string found in stdout.\nStdout was:\n{stdout}",
        )
        all_passed = all_passed and ok

    print()
    if all_passed:
        print("PASS — All checks passed. Ready for Checkpoint 2!")
    else:
        print("FAIL — Some checks did not pass. Review the messages above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
