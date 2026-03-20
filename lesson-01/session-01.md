# Session 1: Your First Vibe

## Read

### What is vibe coding?

Vibe coding is a workflow: you describe what you want in plain language, an AI writes the code, you evaluate the result, and you iterate. That's the whole loop.

```
describe intent → get code → evaluate → iterate
```

The key insight that separates good vibe coding from frustrating vibe coding is this: **describe what you want, not how to build it.** You're not writing pseudocode. You're not dictating architecture. You're describing behavior and letting the AI make implementation choices.

This feels wrong at first. You're a developer — you *know* how to build things. But the AI is better at translating a clear behavioral description into working code than it is at following a half-specified technical plan. When you over-specify the "how," you constrain the AI into your mental model instead of letting it use its own. You end up debugging your instructions instead of debugging code.

### The project

Throughout this lesson, you'll build **dupfinder.py** — a command-line tool that scans a directory and finds duplicate files by content hash. Python, no external dependencies.

It's a perfect first vibe coding project: well-defined behavior, clear success criteria, and small enough that a single prompt can get you most of the way there.

### A well-crafted first prompt

Here's a prompt that works well:

> Write a Python script called dupfinder.py that finds duplicate files in a directory. It should accept a directory path as a command-line argument, compare files by their content (using hashing), and print the paths of any duplicate files it finds. No external dependencies.

Notice what this prompt does:
- **Names the output** — `dupfinder.py`, Python, command-line
- **Describes the behavior** — accepts a directory, finds duplicates by content hash, prints paths
- **Sets a constraint** — no external dependencies

Notice what it *doesn't* do:
- Doesn't specify which hashing algorithm to use
- Doesn't dictate how to structure the code (classes vs functions)
- Doesn't prescribe output formatting
- Doesn't mention `argparse`, `hashlib`, or `os.walk`

The AI will make all those choices, and it'll probably make reasonable ones. If it doesn't, that's what Session 2 is for.

## Do

1. Open your AI coding tool (Claude Code, Cursor, Copilot — whatever you use).
2. Write your own version of the prompt above. Use the example as a guide, but put it in your own words. Experiment — the point is to develop your own prompting instincts.
3. Save the output as `dupfinder.py`.
4. Run it against any directory on your machine:

```bash
python dupfinder.py /path/to/some/directory
```

Does it run without errors? Does the output make sense?

### Checkpoint

Run the verification script to confirm your script meets the baseline requirements:

```bash
python lesson-01/checkpoints/checkpoint-01/verify.py path/to/your/dupfinder.py
```

If you're stuck, check the reference implementation in `lesson-01/checkpoints/checkpoint-01/` after attempting it yourself.

## Reflect

Take a minute to think about what just happened:

- How long did it take from prompt to working script?
- What implementation choices did the AI make that you didn't specify? (Hashing algorithm? Output format? How it reads files?)
- Did anything in the output surprise you — either positively or negatively?
- Would you have written it differently?

That gap between "what you would have written" and "what the AI produced" is interesting. Sometimes the AI's version is better. Sometimes it's worse. Learning to evaluate that gap quickly is the core skill of vibe coding.

---

**Prompting pattern: "Describe the what, not the how"**

Your first prompt should specify behavior, constraints, and success criteria — not implementation details. Let the AI choose the how.

*Next: [Session 2 — Steering the Output](session-02.md)*
