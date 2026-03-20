import "./App.css";
import WeatherCard from "./components/WeatherCard";
import GitHubCard from "./components/GitHubCard";
import NewsCard from "./components/NewsCard";

export default function App() {
  return (
    <>
      <header className="dashboard-header">
        <h1>Vibe Dashboard</h1>
        <span className="subtitle">Live data from your backend</span>
      </header>

      <main className="dashboard-main">
        <div className="dashboard-grid">
          <WeatherCard />
          <GitHubCard />
          <NewsCard />
        </div>
      </main>
    </>
  );
}
