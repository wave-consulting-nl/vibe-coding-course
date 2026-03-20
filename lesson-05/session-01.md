# Session 1: Divide and Conquer

## Read

### Real projects don't fit in one prompt

In every lesson so far, you've worked on a single thing at a time — a Python script, a Go tool, a React component, a FastAPI server. That's intentional. AI works best on focused, well-defined pieces.

But real projects have multiple components. This lesson's project is a personal dashboard: a Node/Express backend that aggregates data from public APIs, and a React frontend that displays it. Two separate applications that need to work together.

If you try to prompt for the whole thing at once — "build me a full-stack dashboard" — you'll get something, but it'll be a mess. The AI will make contradictory decisions, lose context halfway through, and produce code that doesn't quite connect. Full-stack-in-one-prompt is where vibe coding fails hardest.

### Decompose before prompting

The fix is the most important vibe coding skill for real projects: **break it down first, then prompt for each piece.**

Before you touch your AI tool, sketch the components:

1. **Backend** — Express server with three API endpoints (weather, GitHub repos, news)
2. **Frontend** — React app with three cards, each consuming one backend endpoint
3. **Integration** — connecting the two, fixing data shape mismatches
4. **Polish** — loading states, error handling, responsive layout

That's four focused tasks instead of one sprawling one. Each becomes its own AI conversation with clear inputs and outputs. The AI gets enough context to produce good code, and you keep the big picture in your head.

### The backend prompt

Here's the decomposition in action. You're starting with the backend — and notice how the prompt is specific about endpoints, data sources, and failure handling:

> Create a Node.js Express server running on port 3001 with CORS enabled. Three API endpoints:
>
> 1. GET /api/weather — fetch current weather from Open-Meteo API (https://api.open-meteo.com/v1/forecast?latitude=40.71&longitude=-74.01&current_weather=true). Return the current_weather object. If the API call fails, return fallback data: `{ temperature: 22, windspeed: 10, weathercode: 0 }`.
>
> 2. GET /api/github — fetch public repos from GitHub API (https://api.github.com/users/octocat/repos?sort=updated&per_page=5). Return the array of repos. If the API call fails, return fallback data: an array with one object `{ name: "fallback-repo", description: "GitHub API unavailable", html_url: "https://github.com", stargazers_count: 0 }`.
>
> 3. GET /api/news — fetch top stories from HackerNews (https://hacker-news.firebaseio.com/v0/topstories.json, then fetch details for the first 5 story IDs from https://hacker-news.firebaseio.com/v0/item/{id}.json). Return an array of `{ title, url, score }`. If the API call fails, return fallback data: an array with one object `{ title: "HackerNews unavailable", url: "https://news.ycombinator.com", score: 0 }`.
>
> Use node-fetch or the built-in fetch (Node 18+). Add error logging to the console for failed API calls.

That's a lot of detail — and that's the point. Each endpoint has an API URL, a return shape, and a fallback. The AI can implement each one without guessing.

## Do

1. **Create a project directory** for this lesson. Inside it, create a `backend/` subdirectory.

2. **Send the backend prompt** to your AI tool. Let it generate the Express server.

3. **Install and run it:**

```bash
cd backend
npm init -y
npm install express cors
node server.js
```

(If your generated file has a different name, adjust accordingly.)

4. **Test all three endpoints with curl:**

```bash
# Weather
curl http://localhost:3001/api/weather

# GitHub repos
curl http://localhost:3001/api/github

# News
curl http://localhost:3001/api/news
```

Each should return JSON. If any endpoint errors out, check the console logs and tell your AI the exact error message. The fallback data means you can keep going even if an external API is temporarily down.

5. **Quick review.** Scan the generated code. Does it have:
   - CORS enabled?
   - Error handling with fallbacks for each endpoint?
   - Console logging for failures?

If something's missing, ask the AI to fix the specific gap — don't re-prompt the whole thing.

### Checkpoint

Open `lesson-05/checkpoints/checkpoint-01/CHECKPOINT.md` and confirm your backend meets the checklist.

## Reflect

- You didn't write a "build me a dashboard" prompt. You planned the decomposition, then prompted for one piece. How did that focus affect the output quality?
- The prompt included fallback data for every endpoint. That's a design decision you made — the AI just implemented it. Where else could you make upfront decisions that save debugging later?

---

**Prompting pattern: "Decompose before prompting"**

Before prompting for a multi-component project, sketch the pieces first. Identify each component, its inputs, and its outputs. Then prompt for one piece at a time. The AI produces better code when it has a focused task with clear boundaries. Your job is the decomposition — the architectural thinking that turns a big project into AI-sized chunks.

*Next: [Session 2 — Building the Frontend](session-02.md)*
