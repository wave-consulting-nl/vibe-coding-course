# Session 3: Trust But Verify (in Any Language)

## Read

### The expected-vs-actual pattern

You've been building jsonq for two sessions. You can parse JSON and query nested keys. Now you'll add array indexing — and then try something on your own.

But first, a prompting pattern that's going to become your most-used debugging tool: **describe expected vs actual.**

When code doesn't work, there are really only two things the AI needs to know:

1. What you expected to happen
2. What actually happened

That's it. Not "I think the bug is in the parsing function." Not "maybe it's a type issue." Just: I expected X, I got Y.

> When I run `./jsonq test.json '.users[0].name'`, I expect it to print `Alice`. Instead it prints:
>
> ```
> map[age:30 name:Alice]
> ```
>
> It's returning the whole object at users[0] instead of the .name field within it.

This works because you're giving the AI facts, not theories. The AI can form its own theory from the facts — and it's usually better at that than you are, especially in an unfamiliar language. Your job is to observe accurately and report clearly.

### You don't need to understand the fix

This is the hardest part for experienced developers. When the AI sends back a fix, you'll want to understand *why* it works. And you should — eventually. But you don't need to understand it *before* you try it.

The workflow is:

1. Apply the fix
2. Test it — does the expected output match now?
3. *Then* ask "explain what was wrong and how this fixes it" if you want to understand

Verify first. Understand second. This is backwards from how you normally work, and that's fine. You're optimizing for momentum, not mastery of Go.

## Do

### Part 1: Add array indexing

Ask your AI to add array index support:

> Add array index support to jsonq. I should be able to query `'.users[0]'` to get the first element of the users array, and `'.users[0].name'` to get a field from that element. Keep handling non-array dot-notation paths the same as before.

Build and test:

```bash
go build -o jsonq .
./jsonq test.json '.users[0]'
./jsonq test.json '.users[0].name'
./jsonq test.json '.users[1].age'
```

Expected output:

```
{"age":30,"name":"Alice"}    (or similar — formatting may vary)
Alice
25
```

If the output doesn't match, use the expected-vs-actual pattern:

> I ran `./jsonq test.json '.users[0].name'` and expected `Alice` but got:
>
> ```
> [paste actual output here]
> ```

### Part 2: Checkpoint

```bash
python lesson-02/checkpoints/checkpoint-03/verify.py path/to/your/jsonq/
```

### Part 3: Challenge

You've been following prompts. Now try something on your own.

Pick one of these features (or invent your own) and add it entirely through prompting:

- **Wildcard array access** — `'.users[*].name'` prints all names in the array, one per line
- **Key listing** — `'.users[0] --keys'` prints available keys in an object
- **Raw mode** — a `--raw` flag that prints strings without quotes
- **Error messages** — helpful errors when a key doesn't exist or an index is out of bounds

No guidance this time. You write the prompt, evaluate the output, iterate if needed. You've got the patterns — use them.

## Reflect

This is the end of Lesson 2. You just built a working Go CLI tool. Take a minute.

**What made this possible?**

You didn't learn Go. You didn't read the Go documentation. You didn't study Go's type system or its approach to error handling. You described what you wanted, the AI wrote the Go, you tested the results, and you fed back errors when things broke. The AI was your translator between intent and implementation.

**What were the friction points?**

Think about the moments that slowed you down:
- Did the AI generate code you couldn't evaluate because you didn't know the language?
- Were there errors that took multiple rounds to fix?
- Did you ever feel lost — unsure if the problem was in your prompt, in the AI's code, or in your understanding?

Those friction points don't go away entirely. But they shrink as you get better at the workflow. The patterns you've built — stating your expertise level, feeding back errors verbatim, describing expected vs actual — they work in any language, with any AI tool.

**Three patterns from this lesson:**

1. **State your expertise level** — "I don't know Go" gets you simpler code, more comments, and standard library solutions.
2. **Feed back errors verbatim** — Copy-paste the exact error. Don't paraphrase. The raw text is the diagnosis.
3. **Describe expected vs actual** — Tell the AI what you expected and what you got. Facts, not theories. Let the AI diagnose from accurate observations.

**The takeaway:** Vibe coding makes you language-portable. The language is a detail. The workflow is the skill.

---

**Prompting pattern: "Describe expected vs actual"**

When debugging, state what you expected and what actually happened. Don't guess at the cause — give the AI the facts and let it form its own diagnosis. This works better than your theory, especially in unfamiliar territory.

*Next: [Lesson 3 — Iterate on the Invisible](../lesson-03/session-01.md)*
