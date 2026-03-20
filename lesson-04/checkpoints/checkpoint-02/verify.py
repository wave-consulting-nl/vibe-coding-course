"""
Checkpoint 2 verifier — "Full CRUD"

Usage:
    python verify.py <path-to-solution-dir>

Exercises the complete CRUD lifecycle: create, read single, update,
verify update, delete, verify gone (404).
All HTTP is done with urllib (stdlib only — no requests library needed).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

PORT = 8765
BASE = f"http://localhost:{PORT}"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def http_json(method: str, path: str, body=None):
    """Make an HTTP request and return (status_code, parsed_json_body)."""
    url = BASE + path
    data = json.dumps(body).encode() if body is not None else None
    headers = {"Content-Type": "application/json"} if data else {}
    req = Request(url, data=data, headers=headers, method=method)
    try:
        with urlopen(req) as resp:
            raw = resp.read()
            return resp.status, json.loads(raw) if raw else None
    except HTTPError as exc:
        raw = exc.read()
        return exc.code, json.loads(raw) if raw else None


def start_server(solution_dir: str):
    """
    Copy solution files to a temp directory and start uvicorn there so that
    bookmarks.db is created in the temp dir, not in the solution directory.
    """
    tmp = tempfile.mkdtemp(prefix="cp02_")
    for fname in os.listdir(solution_dir):
        if fname.endswith(".py") or fname == "requirements.txt":
            shutil.copy(os.path.join(solution_dir, fname), os.path.join(tmp, fname))

    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "main:app", "--port", str(PORT)],
        cwd=tmp,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    for _ in range(30):
        try:
            urlopen(f"{BASE}/docs", timeout=1)
            return proc, tmp
        except Exception:
            time.sleep(0.5)

    proc.terminate()
    shutil.rmtree(tmp, ignore_errors=True)
    raise RuntimeError("Server failed to start within 15 seconds.")


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

def run_tests():
    passed = 0
    failed = 0

    def ok(msg):
        nonlocal passed
        passed += 1
        print(f"  PASS  {msg}")

    def fail(msg, detail=""):
        nonlocal failed
        failed += 1
        extra = f" — {detail}" if detail else ""
        print(f"  FAIL  {msg}{extra}")

    # ------------------------------------------------------------------
    # Setup: create a bookmark to work with
    # ------------------------------------------------------------------
    payload = {
        "url": "https://docs.python.org/3/",
        "title": "Python 3 Docs",
        "tags": ["python", "reference"],
        "notes": "Official Python documentation",
    }
    status, body = http_json("POST", "/bookmarks", payload)
    if status != 201 or not isinstance(body, dict) or "id" not in body:
        fail("Setup: POST /bookmarks failed — cannot continue tests")
        print()
        print("Results: 0/0 tests passed (setup failed)")
        sys.exit(1)
    bookmark_id = body["id"]
    print(f"  (setup) Created bookmark id={bookmark_id}")

    # ------------------------------------------------------------------
    # Test 1: GET /bookmarks/{id} returns the correct bookmark
    # ------------------------------------------------------------------
    status, body = http_json("GET", f"/bookmarks/{bookmark_id}")
    if status == 200:
        ok(f"GET /bookmarks/{bookmark_id} returns 200")
    else:
        fail(f"GET /bookmarks/{bookmark_id} should return 200", f"got {status}")

    if isinstance(body, dict) and body.get("id") == bookmark_id:
        ok("GET single bookmark returns correct id")
    else:
        fail("GET single bookmark should return correct id", f"got {body}")

    if isinstance(body, dict) and body.get("title") == "Python 3 Docs":
        ok("GET single bookmark returns correct title")
    else:
        fail("GET single bookmark should return correct title", f"got {body}")

    # ------------------------------------------------------------------
    # Test 2: GET /bookmarks/{id} on missing id returns 404
    # ------------------------------------------------------------------
    status, _ = http_json("GET", "/bookmarks/99999")
    if status == 404:
        ok("GET /bookmarks/99999 returns 404 for missing bookmark")
    else:
        fail("GET /bookmarks/99999 should return 404", f"got {status}")

    # ------------------------------------------------------------------
    # Test 3: PUT /bookmarks/{id} updates the bookmark
    # ------------------------------------------------------------------
    updated_payload = {
        "url": "https://docs.python.org/3/",
        "title": "Python 3 Official Docs",
        "tags": ["python", "reference", "updated"],
        "notes": "Updated notes",
    }
    status, body = http_json("PUT", f"/bookmarks/{bookmark_id}", updated_payload)
    if status == 200:
        ok(f"PUT /bookmarks/{bookmark_id} returns 200")
    else:
        fail(f"PUT /bookmarks/{bookmark_id} should return 200", f"got {status}")

    if isinstance(body, dict) and body.get("title") == "Python 3 Official Docs":
        ok("PUT response contains updated title")
    else:
        fail("PUT response should contain updated title", f"got {body}")

    if isinstance(body, dict) and isinstance(body.get("tags"), list) and "updated" in body["tags"]:
        ok("PUT response contains updated tags")
    else:
        fail("PUT response should contain updated tags", f"got {body}")

    # Verify the update persisted by re-fetching
    status, body = http_json("GET", f"/bookmarks/{bookmark_id}")
    if status == 200 and isinstance(body, dict) and body.get("title") == "Python 3 Official Docs":
        ok("GET after PUT confirms update persisted in database")
    else:
        fail("GET after PUT should show updated title", f"got {body}")

    # ------------------------------------------------------------------
    # Test 4: PUT /bookmarks/{id} on missing id returns 404
    # ------------------------------------------------------------------
    status, _ = http_json("PUT", "/bookmarks/99999", updated_payload)
    if status == 404:
        ok("PUT /bookmarks/99999 returns 404 for missing bookmark")
    else:
        fail("PUT /bookmarks/99999 should return 404", f"got {status}")

    # ------------------------------------------------------------------
    # Test 5: DELETE /bookmarks/{id} removes the bookmark
    # ------------------------------------------------------------------
    status, _ = http_json("DELETE", f"/bookmarks/{bookmark_id}")
    if status == 204:
        ok(f"DELETE /bookmarks/{bookmark_id} returns 204")
    else:
        fail(f"DELETE /bookmarks/{bookmark_id} should return 204", f"got {status}")

    # Confirm it's gone
    status, _ = http_json("GET", f"/bookmarks/{bookmark_id}")
    if status == 404:
        ok("GET after DELETE returns 404 (bookmark is gone)")
    else:
        fail("GET after DELETE should return 404", f"got {status}")

    # Second DELETE should also return 404
    status, _ = http_json("DELETE", f"/bookmarks/{bookmark_id}")
    if status == 404:
        ok("Second DELETE returns 404 (already deleted)")
    else:
        fail("Second DELETE should return 404", f"got {status}")

    # ------------------------------------------------------------------
    # Summary
    # ------------------------------------------------------------------
    print()
    total = passed + failed
    print(f"Results: {passed}/{total} tests passed")
    if failed > 0:
        print("Some tests FAILED. Review the output above.")
        sys.exit(1)
    else:
        print("All tests passed! Checkpoint 2 complete.")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python verify.py <path-to-solution-dir>")
        sys.exit(1)

    solution_dir = os.path.abspath(sys.argv[1])
    if not os.path.isdir(solution_dir):
        print(f"Error: '{solution_dir}' is not a directory.")
        sys.exit(1)

    proc = None
    tmp = None
    try:
        print(f"Starting server from: {solution_dir}")
        proc, tmp = start_server(solution_dir)
        print(f"Server running on port {PORT} (working dir: {tmp})")
        print()
        run_tests()
    finally:
        if proc is not None:
            proc.terminate()
            proc.wait()
        if tmp is not None:
            shutil.rmtree(tmp, ignore_errors=True)
