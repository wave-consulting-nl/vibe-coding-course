"""
verify.py — Checkpoint 2 verification script.

Usage:
    python verify.py path/to/dupfinder.py

Creates nested temp directories with duplicate files spread across levels,
runs the learner's script, and checks that the grouped output is correct.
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
    print("Checkpoint 2 — It finds duplicates\n")

    all_passed = True

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)

        # Create nested structure
        sub_a = tmp_dir / "subdir_a"
        sub_b = tmp_dir / "subdir_b"
        sub_a.mkdir()
        sub_b.mkdir()

        # Pair 1: original at top level, copy buried in subdir_a
        (tmp_dir / "original.txt").write_text("duplicate content pair one")
        (sub_a / "copy_of_original.txt").write_text("duplicate content pair one")

        # Pair 2: two copies in different subdirectories
        (sub_a / "song.mp3.txt").write_text("duplicate content pair two")
        (sub_b / "song_backup.mp3.txt").write_text("duplicate content pair two")

        # Unique file — should NOT appear in output
        (sub_b / "readme.txt").write_text("i am completely unique and should not appear")

        result = subprocess.run(
            [sys.executable, str(script_path), str(tmp_dir)],
            capture_output=True,
            text=True,
        )

        stdout = result.stdout
        stderr = result.stderr

        # Check 1: clean exit
        ok = run_check(
            "Script exits with return code 0",
            result.returncode == 0,
            f"Return code was {result.returncode}. stderr: {stderr.strip()!r}",
        )
        all_passed = all_passed and ok

        # Check 2: files from pair 1 both appear
        has_original = "original.txt" in stdout
        has_copy = "copy_of_original.txt" in stdout
        ok = run_check(
            "Both files in duplicate pair 1 appear in output",
            has_original and has_copy,
            f"Expected both 'original.txt' and 'copy_of_original.txt' in stdout.\n"
            f"original.txt found: {has_original}, copy_of_original.txt found: {has_copy}\n"
            f"Stdout was:\n{stdout}",
        )
        all_passed = all_passed and ok

        # Check 3: files from pair 2 both appear
        has_song = "song.mp3.txt" in stdout
        has_backup = "song_backup.mp3.txt" in stdout
        ok = run_check(
            "Both files in duplicate pair 2 appear in output",
            has_song and has_backup,
            f"Expected both 'song.mp3.txt' and 'song_backup.mp3.txt' in stdout.\n"
            f"song.mp3.txt found: {has_song}, song_backup.mp3.txt found: {has_backup}\n"
            f"Stdout was:\n{stdout}",
        )
        all_passed = all_passed and ok

        # Check 4: the unique file should NOT appear
        has_readme = "readme.txt" in stdout
        ok = run_check(
            "Unique file 'readme.txt' does NOT appear in output",
            not has_readme,
            f"'readme.txt' appeared in stdout but it has no duplicate.\n"
            f"Stdout was:\n{stdout}",
        )
        all_passed = all_passed and ok

        # Check 5: files from subdirectories were found (recursive scan)
        has_sub_a = "subdir_a" in stdout or str(sub_a) in stdout
        ok = run_check(
            "Output includes files from subdirectories (recursive scan confirmed)",
            has_sub_a,
            f"No file from 'subdir_a' found in stdout — recursive scan may not be working.\n"
            f"Stdout was:\n{stdout}",
        )
        all_passed = all_passed and ok

    print()
    if all_passed:
        print("PASS — All checks passed. Ready for Checkpoint 3!")
    else:
        print("FAIL — Some checks did not pass. Review the messages above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
