# Checkpoint 1 — "It runs"

At this stage your script should be able to scan a directory and print every file it finds along with its hash. You don't need to detect duplicates yet — just prove you can walk the directory and compute hashes.

## Checklist

- [ ] Script accepts a directory as a command-line argument
- [ ] Scans files in that directory (non-recursive is fine at this stage)
- [ ] Prints each file path alongside its SHA-256 hash
- [ ] Runs without errors on a normal directory

## How to verify

```
python verify.py path/to/your/dupfinder.py
```

## What to aim for

Running your script manually should produce output like:

```
/tmp/testdir/file_a.txt  3b4c5d...
/tmp/testdir/file_b.txt  3b4c5d...
/tmp/testdir/file_c.txt  9f8e7a...
```

The exact format doesn't matter yet — the important thing is that both the path and the hash appear on the same line (or at least in the same block of output).
