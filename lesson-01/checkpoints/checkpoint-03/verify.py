"""
verify.py — Checkpoint 3 verification script.

Usage:
    python verify.py path/to/dupfinder.py

Tests edge cases: empty subdirectory, symlink (skipped gracefully on Windows
if not enough privileges), and ensures no crash on any of them.
"""

import os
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
    print("Checkpoint 3 — It's solid\n")

    all_passed = True

    # ------------------------------------------------------------------
    # Test 1: Empty directory — should exit cleanly with no output or a
    #         friendly "no duplicates" message.
    # ------------------------------------------------------------------
    print("Test 1: Empty directory")
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        # Leave it empty

        result = subprocess.run(
            [sys.executable, str(script_path), str(tmp_dir)],
            capture_output=True,
            text=True,
        )
        ok = run_check(
            "Script handles empty directory without crashing (exit code 0)",
            result.returncode == 0,
            f"Return code was {result.returncode}.\nstderr: {result.stderr.strip()!r}\nstdout: {result.stdout.strip()!r}",
        )
        all_passed = all_passed and ok
    print()

    # ------------------------------------------------------------------
    # Test 2: Symlink — should be skipped, not followed.
    #         On Windows this may fail without admin rights; we skip gracefully.
    # ------------------------------------------------------------------
    print("Test 2: Symlink handling")
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)

        real_file = tmp_dir / "real.txt"
        real_file.write_text("real file content")

        symlink_path = tmp_dir / "link_to_real.txt"
        symlink_created = False
        try:
            symlink_path.symlink_to(real_file)
            symlink_created = True
        except (OSError, NotImplementedError):
            print("  [SKIP] Symlink creation failed (likely insufficient privileges on Windows).")
            print("         Symlink test skipped — this won't affect your checkpoint result.\n")

        if symlink_created:
            result = subprocess.run(
                [sys.executable, str(script_path), str(tmp_dir)],
                capture_output=True,
                text=True,
            )
            ok = run_check(
                "Script handles symlink without crashing (exit code 0)",
                result.returncode == 0,
                f"Return code was {result.returncode}.\nstderr: {result.stderr.strip()!r}",
            )
            all_passed = all_passed and ok

            # The symlink should NOT cause the real file to appear as a duplicate
            # (since there's only one real copy). "No duplicates" or empty is fine.
            stdout = result.stdout.strip()
            symlink_name = "link_to_real.txt"
            # If the script follows symlinks it would hash the same content twice
            # and falsely report a duplicate. Check it doesn't do that.
            reported_as_dup = symlink_name in result.stdout
            ok = run_check(
                "Symlink is not followed / not reported as a duplicate",
                not reported_as_dup,
                f"The symlink 'link_to_real.txt' appeared in stdout — "
                f"the script may be following symlinks instead of skipping them.\n"
                f"Stdout was:\n{result.stdout}",
            )
            all_passed = all_passed and ok
    print()

    # ------------------------------------------------------------------
    # Test 3: Normal run with duplicates — regression check to ensure
    #         the script still works after adding edge-case handling.
    # ------------------------------------------------------------------
    print("Test 3: Normal duplicates still detected")
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        sub = tmp_dir / "subdir"
        sub.mkdir()

        (tmp_dir / "file_a.txt").write_text("same content")
        (sub / "file_b.txt").write_text("same content")
        (tmp_dir / "unique.txt").write_text("different content")

        result = subprocess.run(
            [sys.executable, str(script_path), str(tmp_dir)],
            capture_output=True,
            text=True,
        )
        ok = run_check(
            "Script still finds duplicates in a normal directory (exit code 0)",
            result.returncode == 0,
            f"Return code was {result.returncode}.\nstderr: {result.stderr.strip()!r}",
        )
        all_passed = all_passed and ok

        has_a = "file_a.txt" in result.stdout
        has_b = "file_b.txt" in result.stdout
        ok = run_check(
            "Both duplicate files appear in output",
            has_a and has_b,
            f"Expected 'file_a.txt' and 'file_b.txt' in stdout.\n"
            f"file_a.txt found: {has_a}, file_b.txt found: {has_b}\n"
            f"Stdout was:\n{result.stdout}",
        )
        all_passed = all_passed and ok

        has_unique = "unique.txt" in result.stdout
        ok = run_check(
            "Unique file does NOT appear in output",
            not has_unique,
            f"'unique.txt' appeared in stdout but has no duplicate.\nStdout was:\n{result.stdout}",
        )
        all_passed = all_passed and ok
    print()

    if all_passed:
        print("PASS — All checks passed. Lesson 1 complete!")
    else:
        print("FAIL — Some checks did not pass. Review the messages above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
