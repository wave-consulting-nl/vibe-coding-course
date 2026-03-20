// Checkpoint 3 — fetches from backend, renders real data.
// No loading/error polish yet (that comes in Checkpoint 4).

import { useState, useEffect } from "react";

const API_BASE = "http://localhost:3001";

export default function GitHubCard() {
  const [repos, setRepos] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetch(`${API_BASE}/api/github`)
      .then((res) => {
        if (!res.ok) throw new Error(`Server returned ${res.status}`);
        return res.json();
      })
      .then(setRepos)
      .catch((err) => setError(err.message));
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
        {error && <p style={{ color: "red" }}>Error: {error}</p>}

        {repos.length === 0 && !error && (
          <p style={{ color: "#718096" }}>Loading…</p>
        )}

        {repos.length > 0 && (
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
