"""
dupfinder.py — Checkpoint 1 reference implementation.

Accepts a directory argument, iterates files (non-recursive),
and prints each file path alongside its SHA-256 hash.

Usage:
    python dupfinder.py <directory>
"""

import hashlib
import sys
from pathlib import Path


def sha256_of_file(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def main():
    if len(sys.argv) < 2:
        print("Usage: python dupfinder.py <directory>", file=sys.stderr)
        sys.exit(1)

    root = Path(sys.argv[1])

    if not root.exists() or not root.is_dir():
        print(f"Error: not a valid directory: {root}", file=sys.stderr)
        sys.exit(1)

    for path in sorted(root.iterdir()):
        if path.is_file():
            digest = sha256_of_file(path)
            print(f"{path}  {digest}")


if __name__ == "__main__":
    main()
