# Session 2: Building the Frontend

## Read

### Tell AI what already exists

You have a working backend with three endpoints. Now you're building a frontend to consume them. Here's the key insight: **AI produces better code when it knows what data it's working with.**

If you prompt "build me a React dashboard," the AI has to invent the data shape. It'll make up field names, guess at the structure, and you'll spend your time fixing mismatches. But if you tell the AI what the backend actually returns, it writes components that match from the start.

This is the pattern: **reference what exists.** When you're building a new component that connects to something you've already built, describe the existing piece in your prompt. You don't need to paste the whole backend file — just the contract. What does each endpoint return?

### The frontend prompt

Notice how this prompt references the backend's API shape:

> Create a React app using Vite in a `frontend/` directory. The app is a personal dashboard with a responsive CSS grid layout (3 columns on desktop, 1 column on mobile).
>
> Three components:
>
> 1. **WeatherCard** — fetches GET http://localhost:3001/api/weather on mount. The response is an object with `temperature` (number), `windspeed` (number), and `weathercode` (number). Display the temperature prominently, wind speed below it.
>
> 2. **GitHubCard** — fetches GET http://localhost:3001/api/github on mount. The response is an array of objects with `name` (string), `description` (string or null), `html_url` (string), and `stargazers_count` (number). Display as a list of repo names linking to their URLs.
>
> 3. **NewsCard** — fetches GET http://localhost:3001/api/news on mount. The response is an array of objects with `title` (string), `url` (string), and `score` (number). Display as a list of story titles linking to their URLs, with scores.
>
> Each card should show "Loading..." while fetching. Use plain CSS or CSS modules — no UI library needed. Clean, minimal design with a dark background.

The data shapes — `temperature`, `windspeed`, `name`, `html_url`, `title`, `score` — come directly from what your backend actually returns. That's not extra work; that's prevention. Every field name you specify is one fewer mismatch to debug later.

## Do

1. **Send the frontend prompt** to your AI tool. Let it scaffold the React app.

2. **Install and run it:**

```bash
cd frontend
npm install
npm run dev
```

The Vite dev server should start, usually on `http://localhost:5173`.

3. **Check the initial render.** Open the browser. You should see three cards. They'll probably show "Loading..." since the backend isn't running yet (or they might already work if you left it running from Session 1).

4. **Start the backend too** (if it's not already running):

```bash
cd backend
node server.js
```

5. **Verify the cards populate.** With both servers running, refresh the frontend. You should see:
   - Weather data (temperature, wind speed)
   - A list of GitHub repos
   - A list of HackerNews stories

   If a card stays on "Loading..." or shows an error, don't panic — that's the topic of the next session.

6. **Quick review.** Look at the component structure. Did the AI:
   - Create separate component files for each card?
   - Use `useEffect` and `useState` for data fetching?
   - Implement the responsive grid?

### Checkpoint

Open `lesson-05/checkpoints/checkpoint-02/CHECKPOINT.md` and confirm your frontend meets the checklist.

## Reflect

- You described the backend's response shape in the frontend prompt. How did that affect the generated component code?
- Compare this to building the backend in Session 1. Each prompt was focused on one layer. Did that make the output easier to evaluate?

---

**Prompting pattern: "Reference what exists"**

When building a component that connects to something you've already built, describe the existing piece in your prompt. Paste the API shape, the function signature, the data model — whatever contract the new code needs to honor. AI can't read your other files (unless your tool supports it). Even if it can, being explicit about the interface produces more reliable results. Reference what exists, and the new code will fit.

*Next: [Session 3 — Connecting the Pieces](session-03.md)*
