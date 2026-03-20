#!/usr/bin/env python3
"""
Checkpoint 2 verification — "Dot Notation Works"

Usage:
    python verify.py <path-to-learner-solution-dir>

Tests:
    .name           → "Vibe Course"
    .settings.theme → "dark"
"""

import os
import shutil
import subprocess
import sys
import tempfile

SAMPLE_JSON = """{
  "name": "Vibe Course",
  "version": 2,
  "users": [
    {"name": "Alice", "role": "admin", "active": true},
    {"name": "Bob", "role": "viewer", "active": false}
  ],
  "settings": {
    "theme": "dark",
    "notifications": {"email": true, "sms": false}
  }
}"""

TEST_CASES = [
    (".name", '"Vibe Course"'),
    (".settings.theme", '"dark"'),
]


def check_go_available():
    if shutil.which("go") is None:
        print("ERROR: 'go' was not found on PATH.")
        print("  Install Go from https://go.dev/dl/ and make sure it is in your PATH,")
        print("  then re-run this script.")
        sys.exit(2)


def run_query(solution_dir, json_path, query):
    result = subprocess.run(
        ["go", "run", "main.go", json_path, query],
        cwd=solution_dir,
        capture_output=True,
        text=True,
        timeout=30,
    )
    return result


def main():
    if len(sys.argv) < 2:
        print(f"Usage: python {os.path.basename(__file__)} <solution-dir>")
        sys.exit(1)

    solution_dir = os.path.abspath(sys.argv[1])

    if not os.path.isdir(solution_dir):
        print(f"ERROR: directory not found: {solution_dir}")
        sys.exit(1)

    check_go_available()

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".json", delete=False
    ) as tmp:
        tmp.write(SAMPLE_JSON)
        tmp_path = tmp.name

    all_passed = True

    try:
        for query, expected in TEST_CASES:
            print(f"Testing query: {query}")
            try:
                result = run_query(solution_dir, tmp_path, query)
            except subprocess.TimeoutExpired:
                print(f"  FAIL — timed out after 30 seconds")
                all_passed = False
                continue

            if result.returncode != 0:
                print(f"  FAIL — exit code {result.returncode}")
                if result.stderr:
                    print(f"  stderr: {result.stderr.strip()}")
                all_passed = False
                continue

            actual = result.stdout.strip()
            if actual == expected:
                print(f"  PASS — got {actual}")
            else:
                print(f"  FAIL — expected {expected!r}, got {actual!r}")
                all_passed = False

    finally:
        os.unlink(tmp_path)

    print()
    if all_passed:
        print("All checks passed. Checkpoint 2 complete!")
    else:
        print("One or more checks failed. Review the output above and try again.")
        sys.exit(1)


if __name__ == "__main__":
    main()
