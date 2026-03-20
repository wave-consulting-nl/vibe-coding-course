// Static fallback data used when external APIs are unavailable.
// The server returns this data if any external fetch fails.

const weatherData = {
  temperature: 72,
  conditions: "Partly Cloudy",
  location: "New York, NY",
  humidity: 58,
  wind: {
    speed: 12,
    direction: "NW",
  },
  forecast: [
    { day: "Tomorrow",  high: 75, low: 61, conditions: "Sunny"  },
    { day: "Wednesday", high: 68, low: 55, conditions: "Rainy"  },
    { day: "Thursday",  high: 70, low: 57, conditions: "Cloudy" },
  ],
};

const githubData = [
  {
    name: "react",
    description: "The library for web and native user interfaces",
    stars: 224000,
    language: "JavaScript",
    lastUpdated: "2024-11-15T10:32:00Z",
  },
  {
    name: "next.js",
    description: "The React Framework for the Web",
    stars: 127000,
    language: "TypeScript",
    lastUpdated: "2024-11-14T18:45:00Z",
  },
  {
    name: "tailwindcss",
    description: "A utility-first CSS framework for rapid UI development",
    stars: 82000,
    language: "CSS",
    lastUpdated: "2024-11-13T09:20:00Z",
  },
  {
    name: "express",
    description: "Fast, unopinionated, minimalist web framework for Node.js",
    stars: 64000,
    language: "JavaScript",
    lastUpdated: "2024-11-10T14:15:00Z",
  },
  {
    name: "vite",
    description: "Next generation frontend tooling. It's fast!",
    stars: 68000,
    language: "TypeScript",
    lastUpdated: "2024-11-12T22:00:00Z",
  },
];

const newsData = [
  {
    title: "Show HN: I built a self-hosted alternative to Google Analytics",
    url: "https://example.com/analytics",
    score: 842,
    author: "techfounder",
  },
  {
    title: "The Unreasonable Effectiveness of Just Showing Up Every Day",
    url: "https://example.com/showing-up",
    score: 731,
    author: "productivity_nerd",
  },
  {
    title: "Ask HN: What's the most underrated programming language in 2024?",
    url: "https://news.ycombinator.com/item?id=99001",
    score: 689,
    author: "curiosity_driven",
  },
  {
    title: "SQLite is not a toy database",
    url: "https://example.com/sqlite-production",
    score: 615,
    author: "dbwatcher",
  },
  {
    title: "How Postgres stores data on disk – this one's a deep dive",
    url: "https://example.com/postgres-storage",
    score: 578,
    author: "database_explorer",
  },
  {
    title: "Why I rewrote my side project in Go after 3 years of Node",
    url: "https://example.com/go-rewrite",
    score: 502,
    author: "goconvert",
  },
  {
    title: "Designing for Accessibility: Beyond the Checklist",
    url: "https://example.com/a11y-design",
    score: 467,
    author: "ux_matters",
  },
  {
    title: "OpenAI releases new model with improved reasoning capabilities",
    url: "https://example.com/new-ai-model",
    score: 443,
    author: "ml_watcher",
  },
  {
    title: "The Return of the 90s Web Aesthetic (and Why It Makes Sense)",
    url: "https://example.com/90s-web",
    score: 389,
    author: "retrodesign",
  },
  {
    title: "Linux kernel 6.12 released with real-time scheduling support",
    url: "https://example.com/linux-6-12",
    score: 354,
    author: "kernel_tracker",
  },
];

module.exports = { weatherData, githubData, newsData };
