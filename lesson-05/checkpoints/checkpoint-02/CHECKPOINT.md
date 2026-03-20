# Checkpoint 2 — Frontend Renders

Your React app must run in the browser and display three card components. No backend connection is needed yet — this is a visual-only check.

## Checklist

- [ ] **React app renders in browser** — running `npm run dev` opens (or points to) a page without a blank screen or console errors
- [ ] **Three card components are visible** — a Weather card, a GitHub card, and a News card appear on the page
- [ ] **Cards have titles / headers** — each card shows a labelled header (e.g. "Weather", "GitHub Repos", "Hacker News")

## How to verify

1. Inside your frontend directory, run:
   ```bash
   npm install
   npm run dev
   ```
2. Open the URL shown in the terminal (usually `http://localhost:5173`).
3. Confirm all three items in the checklist above are true.

## Files required in your frontend directory

```
index.html
package.json
vite.config.js
src/
  main.jsx
  App.jsx
  App.css
  components/
    WeatherCard.jsx
    GitHubCard.jsx
    NewsCard.jsx
```

## Notes

- At this checkpoint the cards do **not** need to fetch real data — static placeholder content or a "Loading…" state is fine.
- The goal is simply to confirm the component tree renders without errors.
- See `reference/` for a minimal working example.
