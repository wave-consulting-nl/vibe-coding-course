# Checkpoint 2 — Full CRUD

## Goal
Extend the bookmark API with the remaining three endpoints so all five CRUD
operations work: Create, Read (list + single), Update, and Delete.

## Checklist

- [ ] **GET /bookmarks/{id} works** — fetching a bookmark by its ID returns the correct resource with a 200 status; requesting a non-existent ID returns 404.
- [ ] **PUT /bookmarks/{id} updates** — sending updated fields replaces the bookmark and the response reflects the new values; the database is durably updated.
- [ ] **DELETE /bookmarks/{id} removes** — after a successful 204 response the bookmark is gone; a second DELETE (or GET) on the same ID returns 404.

## New Endpoints

| Method | Path | Status | Description |
|--------|------|--------|-------------|
| GET | `/bookmarks/{id}` | 200 / 404 | Retrieve a single bookmark |
| PUT | `/bookmarks/{id}` | 200 / 404 | Replace a bookmark's fields |
| DELETE | `/bookmarks/{id}` | 204 / 404 | Remove a bookmark |

## How to Test Manually

```bash
# Create a bookmark first
curl -X POST http://localhost:8000/bookmarks \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "title": "Example"}'
# → returns {"id": 1, ...}

# Read single
curl http://localhost:8000/bookmarks/1

# Update
curl -X PUT http://localhost:8000/bookmarks/1 \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "title": "Updated Title"}'

# Delete
curl -X DELETE http://localhost:8000/bookmarks/1

# Confirm gone
curl http://localhost:8000/bookmarks/1   # → 404
```

## Run the Verifier

```bash
python verify.py path/to/your/solution
```
