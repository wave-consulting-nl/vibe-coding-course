"""
Checkpoint 1 Verifier — Backend Serves Data
============================================
Usage:
    python verify.py <path-to-your-backend-directory>

The script:
  1. Checks that `node` is on PATH.
  2. Copies server.js, package.json, and fallback-data.js to a temp directory.
  3. Starts `node server.js` from that temp directory (using PORT=3002).
  4. Polls localhost:3002 until the server is ready (up to 15 seconds).
  5. Hits /api/weather, /api/github, and /api/news.
  6. Validates that each endpoint returns valid JSON with expected keys.
  7. Terminates the server and cleans up in a finally block.
"""

import sys
import os
import shutil
import subprocess
import tempfile
import time
import json
import urllib.request
import urllib.error

PORT = 3002
BASE_URL = f"http://localhost:{PORT}"
REQUIRED_FILES = ["server.js", "package.json", "fallback-data.js"]
POLL_INTERVAL = 0.5   # seconds between readiness checks
POLL_TIMEOUT = 15     # seconds before giving up on server start


# ── colour helpers (degrade gracefully on Windows without ANSI) ──────────────

def green(text):
    return f"\033[32m{text}\033[0m"


def red(text):
    return f"\033[31m{text}\033[0m"


def yellow(text):
    return f"\033[33m{text}\033[0m"


def bold(text):
    return f"\033[1m{text}\033[0m"


# ── core helpers ─────────────────────────────────────────────────────────────

def check_node_on_path():
    """Return True if `node` is accessible on PATH."""
    return shutil.which("node") is not None


def copy_backend_files(source_dir, dest_dir):
    """Copy the required backend files into dest_dir."""
    missing = []
    for fname in REQUIRED_FILES:
        src = os.path.join(source_dir, fname)
        if not os.path.isfile(src):
            missing.append(fname)
        else:
            shutil.copy2(src, dest_dir)
    return missing


def start_server(work_dir):
    """Start `node server.js` in work_dir with PORT overridden to PORT."""
    env = os.environ.copy()
    env["PORT"] = str(PORT)
    proc = subprocess.Popen(
        ["node", "server.js"],
        cwd=work_dir,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    return proc


def wait_for_server(timeout=POLL_TIMEOUT):
    """Poll BASE_URL until a 200/4xx response is received or timeout."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            urllib.request.urlopen(BASE_URL, timeout=1)
            return True
        except urllib.error.HTTPError:
            # Server responded — it's up even if the route doesn't exist
            return True
        except (urllib.error.URLError, OSError):
            time.sleep(POLL_INTERVAL)
    return False


def fetch_json(path):
    """
    Fetch BASE_URL + path and return (parsed_json, error_string).
    On success error_string is None; on failure parsed_json is None.
    """
    url = BASE_URL + path
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            raw = resp.read()
            data = json.loads(raw)
            return data, None
    except urllib.error.HTTPError as e:
        return None, f"HTTP {e.code} from {url}"
    except urllib.error.URLError as e:
        return None, f"Connection error: {e.reason}"
    except json.JSONDecodeError as e:
        return None, f"Invalid JSON: {e}"


# ── individual endpoint checks ───────────────────────────────────────────────

def check_weather(data):
    """Validate /api/weather response shape."""
    errors = []
    if not isinstance(data, dict):
        return ["Response is not a JSON object"]
    for key in ("temperature", "conditions", "location"):
        if key not in data:
            errors.append(f"Missing key: '{key}'")
    return errors


def check_github(data):
    """Validate /api/github response shape."""
    errors = []
    if not isinstance(data, list):
        return ["Response is not a JSON array"]
    if len(data) == 0:
        return ["Array is empty — expected at least one repo"]
    first = data[0]
    for key in ("name", "stars"):
        if key not in first:
            errors.append(f"First item missing key: '{key}'")
    return errors


def check_news(data):
    """Validate /api/news response shape."""
    errors = []
    if not isinstance(data, list):
        return ["Response is not a JSON array"]
    if len(data) == 0:
        return ["Array is empty — expected at least one story"]
    first = data[0]
    for key in ("title", "url"):
        if key not in first:
            errors.append(f"First item missing key: '{key}'")
    return errors


# ── result tracking ──────────────────────────────────────────────────────────

class Results:
    def __init__(self):
        self._items = []   # list of (label, passed, detail)

    def record(self, label, passed, detail=""):
        self._items.append((label, passed, detail))

    def print_summary(self):
        print()
        print(bold("─── Checkpoint 1 Results ───────────────────────────────"))
        all_passed = True
        for label, passed, detail in self._items:
            icon = green("PASS") if passed else red("FAIL")
            print(f"  [{icon}] {label}")
            if detail:
                for line in detail.strip().splitlines():
                    print(f"         {yellow(line)}")
            if not passed:
                all_passed = False
        print(bold("────────────────────────────────────────────────────────"))
        if all_passed:
            print(green(bold("  All checks passed! Great work.")))
        else:
            print(red(bold("  Some checks failed. See details above.")))
        print()
        return all_passed


# ── main ─────────────────────────────────────────────────────────────────────

def main():
    if len(sys.argv) < 2:
        print(f"Usage: python {os.path.basename(sys.argv[0])} <backend-directory>")
        sys.exit(1)

    backend_dir = os.path.abspath(sys.argv[1])
    results = Results()

    # ── pre-flight: node on PATH ──────────────────────────────────────────────
    if not check_node_on_path():
        print(red("ERROR: `node` was not found on PATH."))
        print("       Install Node.js from https://nodejs.org and try again.")
        sys.exit(1)

    # ── pre-flight: required files present ───────────────────────────────────
    missing_files = [f for f in REQUIRED_FILES if not os.path.isfile(os.path.join(backend_dir, f))]
    if missing_files:
        print(red(f"ERROR: Missing files in '{backend_dir}':"))
        for f in missing_files:
            print(f"       • {f}")
        sys.exit(1)

    # ── check node_modules ───────────────────────────────────────────────────
    if not os.path.isdir(os.path.join(backend_dir, "node_modules")):
        print(yellow("WARNING: node_modules not found in backend directory."))
        print("         Run `npm install` inside your backend folder first.")

    tmp_dir = tempfile.mkdtemp(prefix="cp1_verify_")
    proc = None

    try:
        # ── copy files ───────────────────────────────────────────────────────
        copy_backend_files(backend_dir, tmp_dir)

        # Copy node_modules if present (avoids needing npm install in temp dir)
        nm_src = os.path.join(backend_dir, "node_modules")
        nm_dst = os.path.join(tmp_dir, "node_modules")
        if os.path.isdir(nm_src):
            # Symlink is faster than a full copy
            try:
                os.symlink(nm_src, nm_dst)
            except (OSError, NotImplementedError):
                shutil.copytree(nm_src, nm_dst)

        # ── start server ─────────────────────────────────────────────────────
        print(f"\nStarting server on port {PORT}…")
        proc = start_server(tmp_dir)

        server_ready = wait_for_server()
        results.record("Server starts on port 3002", server_ready)

        if not server_ready:
            # Capture any output to help with diagnosis
            try:
                out, _ = proc.communicate(timeout=2)
                if out:
                    print(yellow("Server output:"))
                    print(out.decode(errors="replace"))
            except subprocess.TimeoutExpired:
                pass
            results.print_summary()
            return

        # ── /api/weather ─────────────────────────────────────────────────────
        data, err = fetch_json("/api/weather")
        if err:
            results.record("/api/weather returns JSON", False, err)
        else:
            shape_errors = check_weather(data)
            if shape_errors:
                results.record(
                    "/api/weather returns JSON with expected keys",
                    False,
                    "\n".join(shape_errors),
                )
            else:
                results.record(
                    "/api/weather returns JSON with expected keys",
                    True,
                    f"temperature={data['temperature']}, conditions={data['conditions']!r}, location={data['location']!r}",
                )

        # ── /api/github ──────────────────────────────────────────────────────
        data, err = fetch_json("/api/github")
        if err:
            results.record("/api/github returns JSON", False, err)
        else:
            shape_errors = check_github(data)
            if shape_errors:
                results.record(
                    "/api/github returns JSON with expected keys",
                    False,
                    "\n".join(shape_errors),
                )
            else:
                results.record(
                    "/api/github returns JSON with expected keys",
                    True,
                    f"Got {len(data)} repo(s), first: name={data[0]['name']!r}, stars={data[0]['stars']}",
                )

        # ── /api/news ────────────────────────────────────────────────────────
        data, err = fetch_json("/api/news")
        if err:
            results.record("/api/news returns JSON", False, err)
        else:
            shape_errors = check_news(data)
            if shape_errors:
                results.record(
                    "/api/news returns JSON with expected keys",
                    False,
                    "\n".join(shape_errors),
                )
            else:
                results.record(
                    "/api/news returns JSON with expected keys",
                    True,
                    f"Got {len(data)} story/stories, first: {data[0]['title']!r}",
                )

    finally:
        if proc is not None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
        shutil.rmtree(tmp_dir, ignore_errors=True)

    all_passed = results.print_summary()
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
