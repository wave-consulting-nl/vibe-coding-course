# Session 2: Let AI Do the Boring Parts

## Read

### CRUD is boilerplate

You have a working API with two endpoints. Now you need the rest: get a single bookmark, update one, delete one. This is CRUD — Create, Read, Update, Delete — and it's the most tedious part of any backend project. The patterns are identical every time: parse the request, query the database, handle "not found," return the response.

This is exactly where AI saves the most time. You shouldn't be hand-writing your fifth nearly-identical SQL query. You shouldn't be copy-pasting endpoint handlers and tweaking field names. This is mechanical work, and mechanical work is the AI's job.

### Trust but verify

Here's the catch. Just because code is boring doesn't mean it can't have bugs. CRUD endpoints are where you'll find:

- **SQL injection** — is the AI using parameterized queries, or is it string-concatenating user input into SQL? This matters.
- **Wrong HTTP status codes** — does a failed DELETE return 404 or silently succeed? Does a POST return 201 or 200?
- **Incomplete operations** — does UPDATE actually update all the fields you expect? Does DELETE actually delete, or does it just return a success message?
- **Missing error handling** — what happens when you request a bookmark ID that doesn't exist?

AI-generated CRUD is usually *close to right*. But "close to right" in an API means returning wrong data or silently failing. So the workflow is: let AI write it fast, then you read it carefully.

### Reference existing code

One trick for keeping AI-generated code consistent: tell it to follow what's already there.

> Add PUT /bookmarks/{id}, DELETE /bookmarks/{id}, and GET /bookmarks/{id} endpoints. Follow the same patterns as the existing endpoints.

"Follow the same patterns" is a simple phrase that does a lot of work. It tells the AI to match the existing code style, database access patterns, error handling approach, and response format. Without it, the AI might introduce a completely different way of doing the same thing.

## Do

### Part 1: Add the remaining endpoints

Prompt your AI to add the missing CRUD endpoints:

> Add these endpoints, following the same patterns as the existing POST and GET /bookmarks:
>
> - GET /bookmarks/{id} — return a single bookmark by ID, 404 if not found
> - PUT /bookmarks/{id} — update a bookmark by ID, 404 if not found, return the updated bookmark
> - DELETE /bookmarks/{id} — delete a bookmark by ID, 404 if not found, return a confirmation message

Apply the changes and make sure the server still runs:

```bash
uvicorn main:app --reload
```

### Part 2: Review the generated code

Before you test, **read the code the AI wrote.** This is the skill — not just accepting output, but evaluating it. Look for:

1. **SQL injection risk.** Find the SQL queries. Are they using parameterized queries with `?` placeholders?

   Safe:
   ```python
   cursor.execute("SELECT * FROM bookmarks WHERE id = ?", (bookmark_id,))
   ```

   Dangerous:
   ```python
   cursor.execute(f"SELECT * FROM bookmarks WHERE id = {bookmark_id}")
   ```

   If you see string formatting in SQL queries, tell the AI to fix it:

   > The DELETE endpoint uses an f-string in the SQL query. Change it to use a parameterized query with ? placeholder to prevent SQL injection.

2. **404 handling.** Does each endpoint actually check if the bookmark exists? A GET that returns `None` with a 200 status is a bug.

3. **UPDATE completeness.** Does PUT update all the fields (url, title, tags, notes), or did the AI skip some?

4. **DELETE behavior.** Does it actually delete the row, or just return a success message without running the delete?

### Part 3: Test it

Use the FastAPI docs at `http://localhost:8000/docs` or curl:

```bash
# Create a bookmark
curl -X POST http://localhost:8000/bookmarks \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "title": "Test", "tags": "demo", "notes": "Testing CRUD"}'

# Get it by ID (use the ID from the POST response)
curl http://localhost:8000/bookmarks/1

# Update it
curl -X PUT http://localhost:8000/bookmarks/1 \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "title": "Updated Title", "tags": "demo,updated", "notes": "Modified"}'

# Verify the update
curl http://localhost:8000/bookmarks/1

# Delete it
curl -X DELETE http://localhost:8000/bookmarks/1

# Confirm deletion — should 404
curl http://localhost:8000/bookmarks/1
```

If anything doesn't work right, describe the problem to your AI and iterate.

### Checkpoint

Open `lesson-04/checkpoints/checkpoint-02/CHECKPOINT.md` and confirm your app meets the checklist.

## Reflect

- Did the AI follow the patterns from the existing endpoints, or did it introduce new patterns?
- Did you find any issues during code review? SQL injection, missing 404s, incomplete updates?
- How long did it take to generate all three endpoints versus how long it would take to write them by hand?

You now have a complete CRUD API. The AI wrote all the boilerplate — and it probably took under five minutes. But you reviewed it for real issues. That's the balance: let AI handle the boring parts, but own the quality.

---

**Prompting pattern: "Follow existing patterns"**

When adding to code that already has established patterns, tell the AI explicitly: "follow the same patterns as the existing code." This keeps database access, error handling, response format, and code style consistent. Without this cue, AI tends to introduce variation for variation's sake.

*Next: [Session 3 — Constraints and Quality](session-03.md)*
