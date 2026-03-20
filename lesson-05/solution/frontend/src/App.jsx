import { useState, useEffect } from "react";
import "./App.css";
import WeatherCard from "./components/WeatherCard";
import GitHubCard from "./components/GitHubCard";
import NewsCard from "./components/NewsCard";

const REFRESH_INTERVAL = 300000; // 5 minutes

export default function App() {
  // Incrementing this forces each card to remount and re-fetch
  const [refreshKey, setRefreshKey] = useState(0);

  useEffect(() => {
    const interval = setInterval(() => {
      setRefreshKey((k) => k + 1);
    }, REFRESH_INTERVAL);

    return () => clearInterval(interval);
  }, []);

  return (
    <>
      <header className="dashboard-header">
        <h1>Vibe Dashboard</h1>
        <span className="subtitle">Live data · refreshes every 5 min</span>
      </header>

      <main className="dashboard-main">
        <div className="dashboard-grid">
          <WeatherCard key={`weather-${refreshKey}`} />
          <GitHubCard key={`github-${refreshKey}`} />
          <NewsCard key={`news-${refreshKey}`} />
        </div>
      </main>
    </>
  );
}
