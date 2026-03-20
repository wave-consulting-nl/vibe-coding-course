# Checkpoint 3 — Validated and Filtered

## Goal
Add input validation that rejects bad data with clear error messages, and
implement tag-based filtering on `GET /bookmarks`.

## Checklist

- [ ] **Invalid URL returns 422** — posting a bookmark with a non-URL string in the `url` field (e.g. `"not-a-url"`) returns HTTP 422 Unprocessable Entity.
- [ ] **Empty title returns 422** — posting a bookmark with an empty string `""` as the title returns HTTP 422 Unprocessable Entity.
- [ ] **`?tag=` filters results** — `GET /bookmarks?tag=python` returns only bookmarks that have `"python"` in their tags list; bookmarks without that tag are excluded.

## How It Works

### Validation
FastAPI + Pydantic handle validation automatically when your models are correct:
- `url: HttpUrl` — Pydantic's `HttpUrl` type rejects anything that isn't a valid HTTP/HTTPS URL.
- `model_config = {"str_min_length": 1}` — enforces that string fields like `title` cannot be empty.

### Tag Filtering
The `GET /bookmarks` handler accepts an optional `tag` query parameter. When
provided, only bookmarks whose tags list contains that exact tag are returned.

```python
from fastapi import Query
from typing import Optional

@app.get("/bookmarks", response_model=list[BookmarkResponse])
def list_bookmarks(tag: Optional[str] = Query(default=None)):
    if tag:
        # Filter by tag...
```

## How to Test Manually

```bash
# Invalid URL → 422
curl -X POST http://localhost:8000/bookmarks \
  -H "Content-Type: application/json" \
  -d '{"url": "not-a-url", "title": "Bad"}'

# Empty title → 422
curl -X POST http://localhost:8000/bookmarks \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "title": ""}'

# Create two bookmarks with different tags
curl -X POST http://localhost:8000/bookmarks \
  -H "Content-Type: application/json" \
  -d '{"url": "https://python.org", "title": "Python", "tags": ["python"]}'
curl -X POST http://localhost:8000/bookmarks \
  -H "Content-Type: application/json" \
  -d '{"url": "https://rust-lang.org", "title": "Rust", "tags": ["rust"]}'

# Filter — should return only the Python bookmark
curl http://localhost:8000/bookmarks?tag=python
```

## Run the Verifier

```bash
python verify.py path/to/your/solution
```
