"""
Checkpoint 3 verifier — "Validated and filtered"

Usage:
    python verify.py <path-to-solution-dir>

Tests:
  - Invalid URL → 422
  - Empty title → 422
  - ?tag= query parameter filters results correctly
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
    tmp = tempfile.mkdtemp(prefix="cp03_")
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
    # Test 1: Invalid URL returns 422
    # ------------------------------------------------------------------
    status, body = http_json("POST", "/bookmarks", {
        "url": "not-a-url",
        "title": "Bad URL Test",
    })
    if status == 422:
        ok("POST with invalid URL returns 422 Unprocessable Entity")
    else:
        fail("POST with invalid URL should return 422", f"got {status}: {body}")

    # ------------------------------------------------------------------
    # Test 2: Empty title returns 422
    # ------------------------------------------------------------------
    status, body = http_json("POST", "/bookmarks", {
        "url": "https://example.com",
        "title": "",
    })
    if status == 422:
        ok("POST with empty title returns 422 Unprocessable Entity")
    else:
        fail("POST with empty title should return 422", f"got {status}: {body}")

    # ------------------------------------------------------------------
    # Test 3: Missing required field (no title) returns 422
    # ------------------------------------------------------------------
    status, body = http_json("POST", "/bookmarks", {
        "url": "https://example.com",
    })
    if status == 422:
        ok("POST with missing title field returns 422 Unprocessable Entity")
    else:
        fail("POST with missing title field should return 422", f"got {status}: {body}")

    # ------------------------------------------------------------------
    # Test 4: Tag filtering
    # ------------------------------------------------------------------
    # Create three bookmarks with distinct tags
    bookmarks_to_create = [
        {"url": "https://python.org", "title": "Python", "tags": ["python", "language"]},
        {"url": "https://rust-lang.org", "title": "Rust", "tags": ["rust", "language"]},
        {"url": "https://fastapi.tiangolo.com", "title": "FastAPI", "tags": ["python", "web"]},
    ]
    created_ids = []
    setup_ok = True
    for bm in bookmarks_to_create:
        status, body = http_json("POST", "/bookmarks", bm)
        if status != 201 or not isinstance(body, dict) or "id" not in body:
            fail(f"Setup: failed to create bookmark '{bm['title']}'", f"got {status}: {body}")
            setup_ok = False
        else:
            created_ids.append(body["id"])

    if not setup_ok:
        print()
        total = passed + failed
        print(f"Results: {passed}/{total} tests passed (setup for filtering failed)")
        sys.exit(1)

    print(f"  (setup) Created bookmarks with ids={created_ids}")

    # Filter by "python" — should return Python and FastAPI, NOT Rust
    status, body = http_json("GET", "/bookmarks?tag=python")
    if status == 200:
        ok("GET /bookmarks?tag=python returns 200")
    else:
        fail("GET /bookmarks?tag=python should return 200", f"got {status}")

    if isinstance(body, list):
        ok("GET /bookmarks?tag=python returns a list")
        python_titles = [b.get("title") for b in body if isinstance(b, dict)]
        if "Python" in python_titles and "FastAPI" in python_titles:
            ok("?tag=python includes 'Python' and 'FastAPI' bookmarks")
        else:
            fail("?tag=python should include 'Python' and 'FastAPI' bookmarks", f"titles={python_titles}")

        if "Rust" not in python_titles:
            ok("?tag=python excludes 'Rust' bookmark (different tag)")
        else:
            fail("?tag=python should NOT include 'Rust' bookmark", f"titles={python_titles}")
    else:
        fail("GET /bookmarks?tag=python should return a list", f"got type {type(body)}")

    # Filter by "rust" — should return only Rust
    status, body = http_json("GET", "/bookmarks?tag=rust")
    if status == 200 and isinstance(body, list):
        rust_titles = [b.get("title") for b in body if isinstance(b, dict)]
        if "Rust" in rust_titles and "Python" not in rust_titles and "FastAPI" not in rust_titles:
            ok("?tag=rust returns only the 'Rust' bookmark")
        else:
            fail("?tag=rust should return only the 'Rust' bookmark", f"titles={rust_titles}")
    else:
        fail("GET /bookmarks?tag=rust should return 200 with a list", f"got {status}: {body}")

    # Filter by "language" — should return Python and Rust, NOT FastAPI
    status, body = http_json("GET", "/bookmarks?tag=language")
    if status == 200 and isinstance(body, list):
        lang_titles = [b.get("title") for b in body if isinstance(b, dict)]
        if "Python" in lang_titles and "Rust" in lang_titles and "FastAPI" not in lang_titles:
            ok("?tag=language returns 'Python' and 'Rust', excludes 'FastAPI'")
        else:
            fail("?tag=language should return 'Python' and 'Rust' only", f"titles={lang_titles}")
    else:
        fail("GET /bookmarks?tag=language should return 200 with a list", f"got {status}: {body}")

    # No tag filter — should return all bookmarks
    status, body = http_json("GET", "/bookmarks")
    if status == 200 and isinstance(body, list) and len(body) >= 3:
        ok("GET /bookmarks without ?tag= returns all bookmarks")
    else:
        fail("GET /bookmarks without ?tag= should return all bookmarks", f"got {status}: {body}")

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
        print("All tests passed! Checkpoint 3 complete.")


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
