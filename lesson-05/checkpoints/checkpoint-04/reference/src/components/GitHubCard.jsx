import { useState, useEffect } from "react";

const API_BASE = "http://localhost:3001";

export default function GitHubCard() {
  const [repos, setRepos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    let cancelled = false;

    async function fetchRepos() {
      setLoading(true);
      setError(null);
      try {
        const res = await fetch(`${API_BASE}/api/github`);
        if (!res.ok) throw new Error(`Server returned ${res.status}`);
        const json = await res.json();
        if (!cancelled) setRepos(json);
      } catch (err) {
        if (!cancelled) setError(err.message);
      } finally {
        if (!cancelled) setLoading(false);
      }
    }

    fetchRepos();
    return () => {
      cancelled = true;
    };
  }, []);

  function formatDate(isoString) {
    if (!isoString) return "";
    const d = new Date(isoString);
    return d.toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" });
  }

  return (
    <div className="card">
      <div className="card-header">GitHub Repos</div>
      <div className="card-body">
        {loading && (
          <div className="loading">
            <div className="spinner" />
            <span>Loading repos…</span>
          </div>
        )}

        {error && (
          <div className="error">
            <span>&#9888;</span>
            <span>Could not load repos: {error}</span>
          </div>
        )}

        {!loading && !error && repos.length === 0 && (
          <div className="loading">
            <span>No repositories found.</span>
          </div>
        )}

        {!loading && !error && repos.length > 0 && (
          <div className="repo-list">
            {repos.map((repo) => (
              <div className="repo-item" key={repo.name}>
                <div className="repo-name">{repo.name}</div>
                {repo.description && (
                  <div className="repo-description">{repo.description}</div>
                )}
                <div className="repo-meta">
                  <span className="repo-meta-item">
                    <span role="img" aria-label="stars">&#9733;</span>
                    {repo.stars.toLocaleString()}
                  </span>
                  {repo.language && repo.language !== "Unknown" && (
                    <span className="repo-meta-item">
                      <span className="lang-dot" />
                      {repo.language}
                    </span>
                  )}
                  {repo.lastUpdated && (
                    <span className="repo-meta-item">
                      Updated {formatDate(repo.lastUpdated)}
                    </span>
                  )}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
