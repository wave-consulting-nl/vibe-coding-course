# Checkpoint 2 — "It finds duplicates"

At this stage your script should actually detect duplicates. That means scanning subdirectories recursively, grouping files that share the same hash, and only reporting groups that have 2 or more members.

## Checklist

- [ ] Recursively scans subdirectories (not just the top-level directory)
- [ ] Groups files by their content hash
- [ ] Only shows groups with 2 or more files (skips unique files)

## How to verify

```
python verify.py path/to/your/dupfinder.py
```

## What to aim for

Running your script should produce grouped output like:

```
Duplicate group 1 (sha256: 3b4c5d6e7f8a9b0c...):
  /tmp/testdir/subdir/copy.txt
  /tmp/testdir/original.txt
```

Only files that actually share content should be listed. Files that are unique should not appear at all.
