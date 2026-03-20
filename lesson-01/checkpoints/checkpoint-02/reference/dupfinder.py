"""
dupfinder.py — Checkpoint 2 reference implementation.

Recursively scans a directory tree, groups files by SHA-256 hash,
and prints only groups with 2 or more files (duplicates).

Usage:
    python dupfinder.py <directory>
"""

import hashlib
import sys
from collections import defaultdict
from pathlib import Path


def sha256_of_file(path: Path) -> str | None:
    hasher = hashlib.sha256()
    try:
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                hasher.update(chunk)
    except PermissionError:
        return None
    return hasher.hexdigest()


def main():
    if len(sys.argv) < 2:
        print("Usage: python dupfinder.py <directory>", file=sys.stderr)
        sys.exit(1)

    root = Path(sys.argv[1])

    if not root.exists() or not root.is_dir():
        print(f"Error: not a valid directory: {root}", file=sys.stderr)
        sys.exit(1)

    hash_map: dict[str, list[Path]] = defaultdict(list)

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        digest = sha256_of_file(path)
        if digest is not None:
            hash_map[digest].append(path)

    duplicates = {digest: paths for digest, paths in hash_map.items() if len(paths) >= 2}

    if not duplicates:
        print("No duplicates found.")
        return

    for group_num, (digest, paths) in enumerate(duplicates.items(), start=1):
        print(f"Duplicate group {group_num} (sha256: {digest[:16]}...):")
        for path in paths:
            print(f"  {path}")
        print()


if __name__ == "__main__":
    main()
