# Checkpoint 3 — "It's solid"

At this stage your script should handle the messy real world: empty directories, files you can't read, and symlinks. None of these should cause a crash.

## Checklist

- [ ] Handles empty directories gracefully (prints a clean message, exits normally)
- [ ] Skips files it cannot read due to permission errors (prints a warning, continues)
- [ ] Skips symlinks rather than following them (prints a warning, continues)
- [ ] Exits cleanly with no unhandled exceptions in all edge cases

## How to verify

```
python verify.py path/to/your/dupfinder.py
```

Note: on Windows, creating symlinks may require administrator privileges. If symlink creation fails, that specific test is skipped automatically — it won't count against you.

## What to aim for

Your script should never crash. Instead it should print warnings to stderr for anything it skips, and clean output to stdout for any actual duplicates it finds.

```
Warning: symlink, skipping: /tmp/testdir/link_to_file
Warning: permission denied, skipping: /tmp/testdir/secret.txt
No duplicates found.
```
