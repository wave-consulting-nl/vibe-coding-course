# Session 3: Edge Cases and Polish

## Read

### Verify, don't trust

Here's the uncomfortable truth about vibe coding: the AI will say "I've added error handling" and sometimes it hasn't. Or it added a try/except that catches everything and silently passes. Or it handles the case you mentioned but not the three related cases you didn't.

This isn't a reason to avoid AI-generated code. It's a reason to **test the claims**. This is the same skill you use in code review — except faster, because you can generate test scenarios with the same AI that wrote the code.

The pattern is:

1. Ask the AI to handle edge cases
2. Then actually *test* those edge cases yourself
3. When it fails, feed back what happened

For a file duplicate finder, the interesting edge cases are:
- **Empty directories** — does it handle them gracefully, or crash?
- **Unreadable files** — permission errors shouldn't kill the whole scan
- **Symlinks** — follow them? Ignore them? Either is fine, but it should be intentional
- **Single file directories** — no duplicates to find, output should be clean
- **Very large files** — does it read the entire file into memory?

### Prompting for robustness

> Add error handling to dupfinder.py: skip files that can't be read (permission errors, etc.) with a warning to stderr, handle empty directories gracefully (print a message and exit cleanly), and don't follow symlinks.

Then test it:

```bash
# Empty directory
mkdir /tmp/empty_test
python dupfinder.py /tmp/empty_test

# Directory that doesn't exist
python dupfinder.py /tmp/nonexistent

# A directory you know has files (did it still work after the changes?)
python dupfinder.py /path/to/your/test/directory
```

Did the AI actually handle all three cases? Or did it handle the first one and forget the others? Check.

## Do

### Part 1: Edge case handling

1. Ask your AI to add edge case handling to your dupfinder. Be specific about what cases you want covered.
2. **Test each case manually.** Don't just trust that the AI did it.
3. If a case isn't handled properly, feed back exactly what happened and iterate.

### Part 2: Checkpoint

```bash
python lesson-01/checkpoints/checkpoint-03/verify.py path/to/your/dupfinder.py
```

### Part 3: Challenge

Pick a feature and add it entirely through prompting. Some ideas:

- **Output formats** — add `--format json` or `--format csv` flags
- **File size display** — show the size of each duplicate group
- **Minimum size filter** — `--min-size 1MB` to ignore small files
- **Summary statistics** — total duplicates found, total wasted space

This is unstructured on purpose. You pick the feature, you write the prompt, you evaluate the result. That's the workflow.

## Reflect

This is the end of Lesson 1. Take a few minutes to think about what you've learned — not about Python or file hashing, but about the workflow itself.

**Three patterns from this lesson:**

1. **Describe the what, not the how** — Your first prompt should specify behavior and constraints. Let the AI choose the implementation.
2. **Be specific about what's wrong, not that it's wrong** — Directed iteration beats vague requests. Name the exact change you want.
3. **Verify, don't trust** — AI will claim it handled edge cases. Test them. Feed back failures. This is code review at the speed of conversation.

**Questions to carry forward:**

- When did you feel most productive — the first prompt, the iteration phase, or the edge case phase?
- How did your prompts change over the three sessions? Did you get more specific? More concise?
- What would you do differently if you started over?

You built a working command-line tool in under an hour, mostly by describing what you wanted. The next lesson will push harder: you'll build something in a language you've never used.

---

**Prompting pattern: "Verify, don't trust"**

After asking AI to handle edge cases or add error handling, test each case manually. The AI's confidence in its own output is not evidence that it works.

*Next: [Lesson 2 — Unfamiliar Territory](../lesson-02/session-01.md)*
