# Session 2: Steering the Output

## Read

### Directed iteration

Your dupfinder probably works. It probably also only scans top-level files, dumps output in a flat list, and has a few rough edges. That's fine — that's expected. The first prompt gets you 70% of the way. The next 30% is where vibe coding skill actually lives.

The instinct is to throw away the output and write a better prompt from scratch. Resist that. Instead, **iterate directionally** — tell the AI exactly what to change, and leave everything else alone.

This is the difference:

**Bad prompt:**

> Make dupfinder.py better.

This gives the AI no signal. "Better" how? It might refactor things that were fine, add features you don't want, or change the output format you liked.

**Good prompt:**

> Update dupfinder.py to scan directories recursively (including subdirectories) and group the output by hash — only show groups where 2 or more files share the same content. Print each group with a blank line between them.

This is specific about:
- **What to add** — recursive scanning
- **How to change the output** — grouped by hash, only duplicates
- **A formatting detail** — blank lines between groups

The AI keeps everything else intact and applies the changes surgically. You're steering, not starting over.

### Feed back error messages verbatim

When something breaks, copy the full error message and paste it into your next prompt. Don't paraphrase. Don't summarize. The AI is trained on millions of stack traces — give it the raw text and it'll usually know exactly what's wrong.

> When I run `python dupfinder.py /tmp/test`, I get this error:
>
> ```
> Traceback (most recent call last):
>   File "dupfinder.py", line 23, in <module>
>     scan_directory(args.path)
> TypeError: scan_directory() takes 0 positional arguments but 1 was given
> ```
>
> Fix this.

Short, precise, includes the exact error. That's all you need.

## Do

Time to iterate on your dupfinder. Send your AI these requests (in your own words — adapt them to what your script actually needs):

1. **Add recursive scanning** — if it doesn't already scan subdirectories, ask for it.
2. **Group output by hash** — duplicates should be grouped together, with only groups of 2+ files shown.
3. **Run it again** and check the output. If something's off, copy the error or describe the problem specifically and iterate.

```bash
python dupfinder.py /path/to/some/directory
```

How many back-and-forth turns did it take? Most people find that 1-3 targeted prompts get them to a clean result, while vague prompts lead to more rounds of confusion.

### Checkpoint

Run the verification script:

```bash
python lesson-01/checkpoints/checkpoint-02/verify.py path/to/your/dupfinder.py
```

## Reflect

- How many iterations did it take to get recursive scanning and grouped output working?
- Did being specific about what you wanted reduce the number of rounds?
- When something went wrong, was pasting the error message enough for the AI to fix it?
- Did the AI ever change something you *didn't* ask it to change?

That last question matters. AI tools sometimes "helpfully" refactor other parts of your code while making the change you asked for. Noticing when that happens — and pushing back — is part of the workflow.

---

**Prompting pattern: "Be specific about what's wrong, not that it's wrong"**

When iterating, name the exact behavior you want changed. "Make it better" wastes a turn. "Add recursive scanning and group output by hash" gets you there in one.

*Next: [Session 3 — Edge Cases and Polish](session-03.md)*
