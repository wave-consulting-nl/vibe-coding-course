const express = require("express");
const cors = require("cors");
const { weatherData, githubData, newsData } = require("./fallback-data");

const app = express();
const PORT = process.env.PORT || 3001;

app.use(cors());
app.use(express.json());

// Helper: fetch with a 3-second AbortController timeout
async function fetchWithTimeout(url, timeoutMs = 3000) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const response = await fetch(url, { signal: controller.signal });
    return response;
  } finally {
    clearTimeout(timer);
  }
}

// GET /api/weather
// Returns current conditions and a 3-day forecast.
// Falls back to static data if the external API is unreachable.
app.get("/api/weather", async (req, res) => {
  const lat = req.query.lat || "40.7128";
  const lon = req.query.lon || "-74.0060";

  try {
    const url =
      `https://api.open-meteo.com/v1/forecast` +
      `?latitude=${lat}&longitude=${lon}` +
      `&current=temperature_2m,weathercode,relative_humidity_2m,windspeed_10m,winddirection_10m` +
      `&daily=weathercode,temperature_2m_max,temperature_2m_min` +
      `&temperature_unit=fahrenheit&windspeed_unit=mph&forecast_days=4&timezone=America/New_York`;

    const response = await fetchWithTimeout(url);
    if (!response.ok) throw new Error(`Open-Meteo responded ${response.status}`);

    const data = await response.json();

    const wmoConditions = (code) => {
      if (code === 0) return "Clear Sky";
      if (code <= 3)  return "Partly Cloudy";
      if (code <= 49) return "Foggy";
      if (code <= 67) return "Rainy";
      if (code <= 77) return "Snowy";
      if (code <= 82) return "Showers";
      return "Thunderstorm";
    };

    const dayNames = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
    const forecastDays = data.daily.time.slice(1, 4).map((dateStr, i) => {
      const d = new Date(dateStr + "T00:00:00");
      return {
        day: i === 0 ? "Tomorrow" : dayNames[d.getDay()],
        high: Math.round(data.daily.temperature_2m_max[i + 1]),
        low: Math.round(data.daily.temperature_2m_min[i + 1]),
        conditions: wmoConditions(data.daily.weathercode[i + 1]),
      };
    });

    return res.json({
      temperature: Math.round(data.current.temperature_2m),
      conditions: wmoConditions(data.current.weathercode),
      location: "New York, NY",
      humidity: data.current.relative_humidity_2m,
      wind: {
        speed: Math.round(data.current.windspeed_10m),
        direction: data.current.winddirection_10m,
      },
      forecast: forecastDays,
    });
  } catch (err) {
    console.error("Weather API error, using fallback:", err.message);
    return res.json(weatherData);
  }
});

// GET /api/github
// Returns up to 5 recently-updated public repos for a GitHub user.
// Falls back to static data if the GitHub API is unreachable.
app.get("/api/github", async (req, res) => {
  const username = req.query.username || "octocat";

  try {
    const url = `https://api.github.com/users/${encodeURIComponent(username)}/repos?per_page=5&sort=updated`;
    const response = await fetchWithTimeout(url);
    if (!response.ok) throw new Error(`GitHub API responded ${response.status}`);

    const repos = await response.json();

    const formatted = repos.slice(0, 5).map((repo) => ({
      name: repo.name,
      description: repo.description || "",
      stars: repo.stargazers_count,
      language: repo.language || "Unknown",
      lastUpdated: repo.updated_at,
    }));

    return res.json(formatted);
  } catch (err) {
    console.error("GitHub API error, using fallback:", err.message);
    return res.json(githubData);
  }
});

// GET /api/news
// Returns the top 10 HackerNews stories.
// Falls back to static data if the HN API is unreachable.
app.get("/api/news", async (req, res) => {
  try {
    const idsResponse = await fetchWithTimeout(
      "https://hacker-news.firebaseio.com/v0/topstories.json"
    );
    if (!idsResponse.ok) throw new Error(`HN top stories responded ${idsResponse.status}`);

    const ids = await idsResponse.json();
    const top10 = ids.slice(0, 10);

    const stories = await Promise.all(
      top10.map(async (id) => {
        try {
          const storyResponse = await fetchWithTimeout(
            `https://hacker-news.firebaseio.com/v0/item/${id}.json`
          );
          if (!storyResponse.ok) throw new Error(`Story ${id} responded ${storyResponse.status}`);
          const story = await storyResponse.json();
          return {
            title: story.title || "(no title)",
            url: story.url || `https://news.ycombinator.com/item?id=${id}`,
            score: story.score || 0,
            author: story.by || "unknown",
          };
        } catch {
          return null;
        }
      })
    );

    const filtered = stories.filter(Boolean);
    if (filtered.length === 0) throw new Error("No stories returned");

    return res.json(filtered);
  } catch (err) {
    console.error("HackerNews API error, using fallback:", err.message);
    return res.json(newsData);
  }
});

app.listen(PORT, () => {
  console.log(`Dashboard API running on http://localhost:${PORT}`);
});
