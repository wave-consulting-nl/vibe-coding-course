# Session 1: Into the Unknown

## Read

### You don't need to know Go

In Lesson 1, you built a Python tool. Python was probably familiar. This lesson changes that.

Today you're building a JSON query tool in Go. If you don't know Go, perfect. That's the entire point. If you *do* know Go, pretend you don't — the workflow is what matters.

Vibe coding's real power isn't generating code in languages you already know. It's letting you be productive in languages you *don't* know. Need a CLI tool and Go is the right fit? You don't need to spend a week learning Go first. You need to describe what you want clearly and lean on the AI for syntax, idioms, and toolchain setup.

### The project

You'll build **jsonq** — a Go command-line tool that queries JSON files. By the end of the lesson, it'll support dot-notation access (`jsonq data.json '.users[0].name'`). Think of it as a tiny, simplified `jq`.

But first: you need Go installed. And that's actually a great warmup.

### Installing Go (the vibe coding way)

Don't go read the Go installation docs. Ask your AI:

> I need to install Go on my machine. I'm on [Windows/macOS/Linux]. What's the simplest way?

This is vibe coding at its most basic — using AI to navigate unfamiliar tooling. The AI will give you the right commands for your OS. Run them, verify with `go version`, and move on.

### Your first prompt in unfamiliar territory

Here's the key move: **state your expertise level.** Watch the difference:

Without expertise context:

> Create a Go CLI tool that reads a JSON file and prints the parsed contents.

With expertise context:

> Create a Go CLI tool that reads a JSON file passed as the first argument and prints the parsed contents. Set up go.mod. I don't know Go — use only stdlib and keep it simple.

That "I don't know Go" does real work. The AI will:
- Add more comments explaining what each part does
- Avoid clever idioms in favor of readable patterns
- Use standard library instead of third-party packages
- Explain the project structure

You get code you can actually follow, even in a language you've never used.

## Do

1. **Install Go** if you don't have it. Ask your AI how. Verify with:

```bash
go version
```

2. **Create a project directory** for your jsonq tool:

```bash
mkdir jsonq
cd jsonq
```

3. **Prompt your AI** to scaffold the project. Write your own version of this:

> Create a Go CLI tool called jsonq that reads a JSON file passed as the first argument and pretty-prints the parsed contents. Set up go.mod with module name "jsonq". I don't know Go — use only the standard library and keep it simple. Add comments explaining what the code does.

4. **Create a test file** to try it on. Save this as `test.json`:

```json
{
  "name": "jsonq",
  "version": 1,
  "users": [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25}
  ]
}
```

5. **Build and run it:**

```bash
go build -o jsonq .
./jsonq test.json
```

If the build fails, paste the full error to your AI. Go compiler errors are precise — the AI will know exactly what to fix.

6. **Ask "explain what this does"** for anything you don't understand. Pick a block of code that looks unfamiliar and ask:

> Explain what this block does — I'm new to Go:
> ```
> [paste the code block]
> ```

This is not a crutch. This is the workflow. You're building understanding on demand, exactly when you need it.

### Checkpoint

Run the verification script:

```bash
python lesson-02/checkpoints/checkpoint-01/verify.py path/to/your/jsonq/
```

## Reflect

- How did it feel to get working code in a language you don't know?
- Did stating "I don't know Go" change the quality of the AI's output?
- What parts of the generated code made sense even without Go experience? What parts didn't?
- How does "explain this code" compare to reading documentation?

You just set up a Go project, compiled it, and ran it — possibly for the first time ever. The AI handled the syntax. You handled the intent. That division of labor is the whole game.

---

**Prompting pattern: "State your expertise level"**

Telling the AI you're new to a language gets you simpler code, more comments, and standard library solutions. It's not admitting weakness — it's giving the AI the context it needs to produce useful output.

*Next: [Session 2 — Speaking a New Language](session-02.md)*
