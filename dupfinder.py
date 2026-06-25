#!/usr/bin/env python3

from __future__ import annotations

import argparse
import hashlib
import sys
from collections import defaultdict
from pathlib import Path


def hash_file(path: Path, chunk_size: int = 1024 * 1024) -> str | None:
    digest = hashlib.sha256()
    try:
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(chunk_size), b""):
                digest.update(chunk)
    except OSError as exc:
        print(f"warning: skipping {path}: {exc}", file=sys.stderr)
        return None
    return digest.hexdigest()


def find_duplicates(root: Path) -> list[tuple[str, list[Path]]]:
    by_hash: dict[str, list[Path]] = defaultdict(list)

    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.is_file():
            continue
        file_hash = hash_file(path)
        if file_hash is not None:
            by_hash[file_hash].append(path)

    return [(h, paths) for h, paths in by_hash.items() if len(paths) > 1]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find duplicate files in a directory by comparing file contents.",
    )
    parser.add_argument("directory", help="Directory to scan for duplicate files")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    root = Path(args.directory)

    if not root.exists():
        parser.error(f"directory does not exist: {root}")
    if not root.is_dir():
        parser.error(f"path is not a directory: {root}")

    duplicates = find_duplicates(root)

    if not duplicates:
        print("No duplicate files found.")
        return 0

    for index, (file_hash, group) in enumerate(duplicates):
        if index:
            print()
        for path in group:
            print(f"{path}  {file_hash}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
