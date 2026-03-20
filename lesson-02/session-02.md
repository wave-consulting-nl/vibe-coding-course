# Session 2: Speaking a New Language

## Read

### Describe behavior, not syntax

Your jsonq tool can read and print JSON. Now you need it to actually *query* — pull out specific values using dot-notation like `.users[0].name`.

Here's the thing: you probably don't know how to write a string parser in Go. You don't know Go's string manipulation functions. You don't know how `interface{}` works or what a type assertion is. And none of that matters.

You describe the behavior. The AI handles the syntax. When something breaks, you paste the error. That's it.

### Talking to AI about unfamiliar code

When you're working in a language you know, you can spot problems by reading the code. In unfamiliar territory, you need different signals:

1. **Does it compile?** Go won't run if there's a syntax error — the compiler is your first safety net.
2. **Does the output match what you expected?** Run it and compare.
3. **Do the error messages make sense?** If not, paste them to the AI and ask.

You don't need to understand *how* the code works to verify *that* it works. That's a mindset shift worth sitting with.

### Feeding back errors verbatim

Go compiler errors look like this:

```
./main.go:42:15: cannot use result (variable of type interface{}) as type string in argument to fmt.Println
```

When you hit one of these, **paste it exactly as-is.** Don't paraphrase. Don't say "it has a type error on line 42." The AI has seen millions of Go compiler errors. The exact text — the file, the line number, the types involved — gives it everything it needs.

> I got this error when building:
>
> ```
> ./main.go:42:15: cannot use result (variable of type interface{}) as type string in argument to fmt.Println
> ```
>
> Fix this.

Short. Exact. Effective. Paraphrasing loses information. The error message *is* the diagnosis — let the AI read it directly.

## Do

### Part 1: Add dot-notation queries

Ask your AI to add query support. Write your own version of something like:

> Add dot-notation query support to jsonq. It should accept an optional second argument — a query string like `.name` or `.users` — and print just the matched value. If no query is provided, print the whole document like before. Example: `./jsonq test.json '.name'` should print `jsonq`.

Build and test:

```bash
go build -o jsonq .
./jsonq test.json '.name'
./jsonq test.json '.users'
./jsonq test.json '.version'
```

### Part 2: Handle nested paths

Now push it further:

> Add support for nested dot-notation paths. `./jsonq test.json '.users[0].name'` should print `Alice`. For now, just handle the dot-separated keys — we'll add array indexing next session.

Wait — actually, don't worry about array indexing yet. Just get nested key access working:

```bash
# This should work after this step
./jsonq test.json '.name'

# Nested access won't handle [0] yet — that's next session
```

### Part 3: When things go wrong

You will almost certainly hit a build error or get unexpected output at some point. When you do:

**If the build fails**, paste the exact error:

> Build fails with:
>
> ```
> [paste the full error here]
> ```

**If it builds but gives wrong output**, describe what you expected:

> When I run `./jsonq test.json '.name'`, I expected it to print `jsonq` but it prints `map[name:jsonq version:1 ...]` instead. It's printing the whole object, not the specific key.

Both approaches give the AI the signal it needs. The first gives it exact compiler diagnostics. The second gives it a clear expected-vs-actual comparison.

### Checkpoint

```bash
python lesson-02/checkpoints/checkpoint-02/verify.py path/to/your/jsonq/
```

## Reflect

- How many build-error-fix cycles did you go through? Did it get faster each time?
- When you pasted errors verbatim, how quickly did the AI resolve them?
- Did you ever try to describe an error in your own words instead of pasting it? How did that go?
- Can you follow the code better now than at the start? Understanding builds up gradually — you don't need to learn the whole language to get productive in it.

You've been writing Go for two sessions now without ever reading a Go tutorial. The AI is your translator — you describe behavior in plain language, it writes the Go. When the Go is wrong, the compiler tells you, and you relay that back. It's a communication loop, not a knowledge requirement.

---

**Prompting pattern: "Feed back errors verbatim"**

Copy-paste the exact error message. Don't summarize, don't interpret, don't paraphrase. The raw error contains details — line numbers, types, variable names — that the AI uses to diagnose the problem precisely. Your interpretation might accidentally strip the clue it needs.

*Next: [Session 3 — Trust But Verify (in Any Language)](session-03.md)*
