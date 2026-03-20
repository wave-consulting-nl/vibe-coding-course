#!/usr/bin/env python3
"""
Checkpoint 1 verification — "It Compiles"

Usage:
    python verify.py <path-to-learner-solution-dir>

Checks that `go run main.go <sample.json> '.'` produces valid JSON output.
"""

import json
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


def check_go_available():
    if shutil.which("go") is None:
        print("ERROR: 'go' was not found on PATH.")
        print("  Install Go from https://go.dev/dl/ and make sure it is in your PATH,")
        print("  then re-run this script.")
        sys.exit(2)


def main():
    if len(sys.argv) < 2:
        print(f"Usage: python {os.path.basename(__file__)} <solution-dir>")
        sys.exit(1)

    solution_dir = os.path.abspath(sys.argv[1])

    if not os.path.isdir(solution_dir):
        print(f"ERROR: directory not found: {solution_dir}")
        sys.exit(1)

    check_go_available()

    # Write sample.json to a temp file
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".json", delete=False
    ) as tmp:
        tmp.write(SAMPLE_JSON)
        tmp_path = tmp.name

    try:
        print("Running: go run main.go <sample.json> '.'")
        result = subprocess.run(
            ["go", "run", "main.go", tmp_path, "."],
            cwd=solution_dir,
            capture_output=True,
            text=True,
            timeout=30,
        )

        passed = True

        # Check exit code
        if result.returncode != 0:
            print(f"FAIL — program exited with code {result.returncode}")
            if result.stderr:
                print(f"  stderr: {result.stderr.strip()}")
            passed = False
        else:
            stdout = result.stdout.strip()
            # Check output is valid JSON
            try:
                parsed = json.loads(stdout)
                print("PASS — program compiled and produced valid JSON output")
                # Optionally confirm it matches the input
                expected = json.loads(SAMPLE_JSON)
                if parsed == expected:
                    print("PASS — output matches the input JSON document")
                else:
                    print("FAIL — output is valid JSON but does not match the input document")
                    print(f"  got: {stdout[:200]}")
                    passed = False
            except json.JSONDecodeError as exc:
                print(f"FAIL — output is not valid JSON: {exc}")
                print(f"  stdout: {stdout[:200]}")
                passed = False

    except subprocess.TimeoutExpired:
        print("FAIL — program timed out after 30 seconds")
        passed = False
    finally:
        os.unlink(tmp_path)

    print()
    if passed:
        print("All checks passed. Checkpoint 1 complete!")
    else:
        print("One or more checks failed. Review the output above and try again.")
        sys.exit(1)


if __name__ == "__main__":
    main()
