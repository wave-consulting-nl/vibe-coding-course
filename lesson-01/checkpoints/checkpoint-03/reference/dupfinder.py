"""
dupfinder.py — Checkpoint 3 reference implementation (complete solution).

Recursively find duplicate files in a directory tree.
Symlinks and files with permission errors are skipped with a warning.

Usage:
    python dupfinder.py <directory>
"""

import argparse
import hashlib
import sys
from collections import defaultdict
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(
        description="Find duplicate files in a directory tree."
    )
    parser.add_argument(
        "directory",
        type=Path,
        help="Root directory to scan for duplicates.",
    )
    return parser.parse_args()


def sha256_of_file(path: Path) -> str | None:
    """Compute the SHA-256 hash of a file's contents.

    Returns the hex digest string, or None if the file cannot be read.
    """
    hasher = hashlib.sha256()
    try:
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                hasher.update(chunk)
    except PermissionError:
        print(f"Warning: permission denied, skipping: {path}", file=sys.stderr)
        return None
    return hasher.hexdigest()


def find_duplicates(root: Path) -> dict[str, list[Path]]:
    """Walk the directory tree and group files by their SHA-256 hash.

    Skips symlinks and files that raise PermissionError.
    Returns a dict mapping hash -> list of paths (only groups with 2+ files).
    """
    hash_map: dict[str, list[Path]] = defaultdict(list)

    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            print(f"Warning: symlink, skipping: {path}", file=sys.stderr)
            continue
        if not path.is_file():
            continue

        digest = sha256_of_file(path)
        if digest is not None:
            hash_map[digest].append(path)

    return {digest: paths for digest, paths in hash_map.items() if len(paths) >= 2}


def print_duplicates(duplicates: dict[str, list[Path]]) -> None:
    """Print each group of duplicate files."""
    if not duplicates:
        print("No duplicates found.")
        return

    for group_num, (digest, paths) in enumerate(duplicates.items(), start=1):
        print(f"Duplicate group {group_num} (sha256: {digest[:16]}...):")
        for path in paths:
            print(f"  {path}")
        print()


def main():
    args = parse_args()
    root = args.directory

    if not root.exists():
        print(f"Error: directory does not exist: {root}", file=sys.stderr)
        sys.exit(1)
    if not root.is_dir():
        print(f"Error: not a directory: {root}", file=sys.stderr)
        sys.exit(1)

    duplicates = find_duplicates(root)
    print_duplicates(duplicates)


if __name__ == "__main__":
    main()
