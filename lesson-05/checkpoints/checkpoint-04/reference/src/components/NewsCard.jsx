import { useState, useEffect } from "react";

const API_BASE = "http://localhost:3001";

export default function NewsCard() {
  const [stories, setStories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    let cancelled = false;

    async function fetchNews() {
      setLoading(true);
      setError(null);
      try {
        const res = await fetch(`${API_BASE}/api/news`);
        if (!res.ok) throw new Error(`Server returned ${res.status}`);
        const json = await res.json();
        if (!cancelled) setStories(json);
      } catch (err) {
        if (!cancelled) setError(err.message);
      } finally {
        if (!cancelled) setLoading(false);
      }
    }

    fetchNews();
    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <div className="card">
      <div className="card-header">Hacker News</div>
      <div className="card-body">
        {loading && (
          <div className="loading">
            <div className="spinner" />
            <span>Loading stories…</span>
          </div>
        )}

        {error && (
          <div className="error">
            <span>&#9888;</span>
            <span>Could not load news: {error}</span>
          </div>
        )}

        {!loading && !error && stories.length === 0 && (
          <div className="loading">
            <span>No stories found.</span>
          </div>
        )}

        {!loading && !error && stories.length > 0 && (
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
