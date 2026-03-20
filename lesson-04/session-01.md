# Session 1: The Architecture Prompt

## Read

### Your first prompt matters more now

In Lessons 1-3, you jumped straight in — describe what you want, get code, iterate. That works great for single-file scripts and UI components. But you're about to build something with more moving parts: an API with a database, data models, multiple endpoints, and validation logic.

When projects get bigger, your first prompt does more heavy lifting. A vague ask — "build me a bookmark API" — will get you *something*, but the AI will make dozens of decisions for you. Which database library? What does the schema look like? Which fields are required? What's the response format? You'll spend the rest of your time correcting those decisions one by one.

There's a better approach: **write a spec, not a wish.**

### You're the architect

Think of yourself as the architect and the AI as the builder. The architect doesn't lay bricks — but they decide where the walls go. Your job is to make the structural decisions: what technology, what data model, what endpoints, what constraints. The AI's job is to turn that into working code.

Here's what an architecture prompt looks like:

> Build a FastAPI bookmark manager API. SQLite database for storage. Use Pydantic models for request/response validation.
>
> Data model — bookmarks table with columns: id (integer, auto-increment primary key), url (text, required), title (text, required), tags (text, comma-separated), notes (text, optional), created_at (timestamp, auto-set).
>
> Endpoints: POST /bookmarks (accepts url, title, tags, notes — returns the created bookmark with id), GET /bookmarks (returns a list of all bookmarks).
>
> Use Python's stdlib sqlite3 module, not SQLAlchemy. Create the database and table on startup if they don't exist. Return JSON responses.

Compare that to "build me a bookmark API." Same goal, completely different results. The spec prompt locks in the decisions that matter — tech stack, schema, endpoint behavior — and lets the AI handle the implementation details you don't care about.

This is the most important vibe coding skill for backend work. The more structure you put in the first prompt, the less cleanup you do later.

## Do

1. **Create a project directory** for this lesson. You'll build a bookmark manager API.

2. **Write your architecture prompt.** Use the example above as a starting point, but make it yours. The key elements to specify:
   - Framework: FastAPI
   - Database: SQLite via stdlib `sqlite3`
   - Data model: bookmarks with url, title, tags, notes, created_at
   - Endpoints: POST /bookmarks, GET /bookmarks
   - Pydantic models for validation

   Send it to your AI tool and let it generate the scaffold.

3. **Install and run it:**

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

4. **Test the endpoints.** Open `http://localhost:8000/docs` — FastAPI gives you interactive API docs for free. Try creating a bookmark with POST and retrieving all bookmarks with GET.

   You can also test from the terminal:

```bash
curl -X POST http://localhost:8000/bookmarks \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "title": "Example Site", "tags": "test", "notes": "A test bookmark"}'

curl http://localhost:8000/bookmarks
```

5. **Check the structure.** How did the AI organize the code? Is the database logic separate from the route handlers? Are the Pydantic models defined clearly? You specified the architecture — did the AI follow it?

### Checkpoint

Open `lesson-04/checkpoints/checkpoint-01/CHECKPOINT.md` and confirm your app meets the checklist.

## Reflect

- How much did your spec prompt influence the output? Did the AI follow your tech choices?
- What decisions did the AI make on its own? Were they reasonable?
- How does writing a structured spec compare to the quick prompts you used in earlier lessons?

You wrote a spec, the AI built it. The code runs, the endpoints work, and you didn't write a single line. But you made all the decisions that matter — the framework, the schema, the API surface. That's the architect's role.

---

**Prompting pattern: "Write a spec, not a wish"**

For projects with multiple components, write a structured prompt that specifies your tech choices, data model, and endpoint behavior. Lock in the architectural decisions yourself. Let the AI handle the implementation. The more precise your spec, the less time you spend correcting the AI's guesses.

*Next: [Session 2 — Let AI Do the Boring Parts](session-02.md)*
