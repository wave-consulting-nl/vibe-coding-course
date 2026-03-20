"""Checkpoint 1 reference — POST and GET /bookmarks only."""
from datetime import datetime, timezone

from fastapi import FastAPI

from database import get_db, init_db
from models import BookmarkCreate, BookmarkResponse

init_db()

app = FastAPI(
    title="Bookmark Manager",
    description="Checkpoint 1: POST and GET /bookmarks.",
    version="0.1.0",
)


def _row_to_response(row) -> BookmarkResponse:
    tags_raw = row["tags"] or ""
    tags = [t.strip() for t in tags_raw.split(",") if t.strip()] if tags_raw else []
    return BookmarkResponse(
        id=row["id"],
        url=row["url"],
        title=row["title"],
        tags=tags,
        notes=row["notes"],
        created_at=row["created_at"],
    )


@app.post("/bookmarks", response_model=BookmarkResponse, status_code=201)
def create_bookmark(data: BookmarkCreate):
    """Create a new bookmark."""
    tags_str = ",".join(data.tags) if data.tags else ""
    created_at = datetime.now(timezone.utc).isoformat()

    conn = get_db()
    try:
        cursor = conn.execute(
            "INSERT INTO bookmarks (url, title, tags, notes, created_at) VALUES (?, ?, ?, ?, ?)",
            (str(data.url), data.title, tags_str, data.notes, created_at),
        )
        conn.commit()
        bookmark_id = cursor.lastrowid
        row = conn.execute(
            "SELECT * FROM bookmarks WHERE id = ?", (bookmark_id,)
        ).fetchone()
        return _row_to_response(row)
    finally:
        conn.close()


@app.get("/bookmarks", response_model=list[BookmarkResponse])
def list_bookmarks():
    """List all bookmarks."""
    conn = get_db()
    try:
        rows = conn.execute("SELECT * FROM bookmarks ORDER BY id").fetchall()
        return [_row_to_response(row) for row in rows]
    finally:
        conn.close()
