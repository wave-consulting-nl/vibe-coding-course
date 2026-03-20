// Checkpoint 3 — fetches from backend, renders real data.
// No loading/error polish yet (that comes in Checkpoint 4).

import { useState, useEffect } from "react";

const API_BASE = "http://localhost:3001";

export default function NewsCard() {
  const [stories, setStories] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetch(`${API_BASE}/api/news`)
      .then((res) => {
        if (!res.ok) throw new Error(`Server returned ${res.status}`);
        return res.json();
      })
      .then(setStories)
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div className="card">
      <div className="card-header">Hacker News</div>
      <div className="card-body">
        {error && <p style={{ color: "red" }}>Error: {error}</p>}

        {stories.length === 0 && !error && (
          <p style={{ color: "#718096" }}>Loading…</p>
        )}

        {stories.length > 0 && (
          <div className="news-list">
            {stories.map((story, index) => (
              <div className="news-item" key={index}>
                <div className="news-title">
                  <a href={story.url} target="_blank" rel="noopener noreferrer">
                    {story.title}
                  </a>
                </div>
                <div className="news-meta">
                  <span className="news-score">&#9650; {story.score}</span>
                  <span>by {story.author}</span>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
