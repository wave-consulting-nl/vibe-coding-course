# Checkpoint 1 — API Stands Up

## Goal
Get a FastAPI application running with SQLite persistence and two working endpoints:
`POST /bookmarks` and `GET /bookmarks`.

## Checklist

- [ ] **Server starts with uvicorn** — running `uvicorn main:app` starts the server without errors and the `/docs` page is accessible.
- [ ] **POST /bookmarks creates a bookmark** — sending a JSON body with `url`, `title`, and optional `tags`/`notes` returns a 201 response with the created bookmark including an auto-assigned `id` and `created_at` timestamp.
- [ ] **GET /bookmarks returns it** — after creating a bookmark, `GET /bookmarks` returns a list that includes the newly created entry.

## Files Required

| File | Purpose |
|------|---------|
| `main.py` | FastAPI app with `POST /bookmarks` and `GET /bookmarks` |
| `models.py` | Pydantic models: `BookmarkCreate` and `BookmarkResponse` |
| `database.py` | SQLite helpers: `init_db()` and `get_db()` |
| `requirements.txt` | `fastapi` and `uvicorn` |

## How to Test Manually

```bash
# Start the server
uvicorn main:app --reload

# Create a bookmark
curl -X POST http://localhost:8000/bookmarks \
  -H "Content-Type: application/json" \
  -d '{"url": "https://fastapi.tiangolo.com", "title": "FastAPI Docs"}'

# List bookmarks
curl http://localhost:8000/bookmarks
```

## Run the Verifier

```bash
python verify.py path/to/your/solution
```
