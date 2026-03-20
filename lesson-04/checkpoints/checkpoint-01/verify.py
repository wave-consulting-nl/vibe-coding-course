"""
Checkpoint 1 verifier — "API stands up"

Usage:
    python verify.py <path-to-solution-dir>

Starts the learner's FastAPI app on port 8765, POSTs a bookmark,
GETs the list back, and confirms the data round-trips correctly.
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
    tmp = tempfile.mkdtemp(prefix="cp01_")
    # Copy every .py and requirements.txt file from the solution directory.
    for fname in os.listdir(solution_dir):
        if fname.endswith(".py") or fname == "requirements.txt":
            shutil.copy(os.path.join(solution_dir, fname), os.path.join(tmp, fname))

    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "main:app", "--port", str(PORT)],
        cwd=tmp,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    # Poll until the server responds (up to 15 seconds).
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
    # Test 1: POST /bookmarks returns 201 with the created bookmark
    # ------------------------------------------------------------------
    payload = {
        "url": "https://fastapi.tiangolo.com",
        "title": "FastAPI Docs",
        "tags": ["python", "api"],
        "notes": "Official FastAPI documentation",
    }
    status, body = http_json("POST", "/bookmarks", payload)
    if status == 201:
        ok("POST /bookmarks returns 201")
    else:
        fail("POST /bookmarks should return 201", f"got {status}")

    bookmark_id = None
    if isinstance(body, dict) and "id" in body:
        bookmark_id = body["id"]
        ok("Response body contains 'id'")
    else:
        fail("Response body should contain 'id'", f"got {body}")

    if isinstance(body, dict) and body.get("url", "").startswith("https://fastapi.tiangolo.com"):
        ok("Response body contains correct 'url'")
    else:
        fail("Response body should contain 'url'", f"got {body}")

    if isinstance(body, dict) and body.get("title") == "FastAPI Docs":
        ok("Response body contains correct 'title'")
    else:
        fail("Response body should contain 'title'", f"got {body}")

    if isinstance(body, dict) and isinstance(body.get("tags"), list) and set(body["tags"]) == {"python", "api"}:
        ok("Response body contains correct 'tags'")
    else:
        fail("Response body should contain 'tags' list", f"got {body}")

    if isinstance(body, dict) and "created_at" in body:
        ok("Response body contains 'created_at'")
    else:
        fail("Response body should contain 'created_at'", f"got {body}")

    # ------------------------------------------------------------------
    # Test 2: GET /bookmarks returns the bookmark we just created
    # ------------------------------------------------------------------
    status2, body2 = http_json("GET", "/bookmarks")
    if status2 == 200:
        ok("GET /bookmarks returns 200")
    else:
        fail("GET /bookmarks should return 200", f"got {status2}")

    if isinstance(body2, list):
        ok("GET /bookmarks returns a list")
    else:
        fail("GET /bookmarks should return a list", f"got type {type(body2)}")

    if isinstance(body2, list) and len(body2) >= 1:
        ok("GET /bookmarks list has at least one item")
    else:
        fail("GET /bookmarks list should have at least one item", f"got {body2}")

    if bookmark_id is not None and isinstance(body2, list):
        ids = [b.get("id") for b in body2 if isinstance(b, dict)]
        if bookmark_id in ids:
            ok("GET /bookmarks list contains the created bookmark by id")
        else:
            fail("GET /bookmarks list should contain the created bookmark", f"ids={ids}")

    # Summary
    print()
    total = passed + failed
    print(f"Results: {passed}/{total} tests passed")
    if failed > 0:
        print("Some tests FAILED. Review the output above.")
        sys.exit(1)
    else:
        print("All tests passed! Checkpoint 1 complete.")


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
