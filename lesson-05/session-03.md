# Session 3: Connecting the Pieces

## Read

### The seam is where things break

You have a backend and a frontend. Maybe they already work together. Maybe they don't. Either way, this session is about the most common failure mode in AI-generated multi-component projects: **the seam between components.**

The backend returns `{ temperature: 22, windspeed: 10 }`. The frontend tries to render `data.temp` and `data.wind_speed`. Both sides are individually correct — the AI produced valid code each time — but they don't agree on the contract. This is the integration gap, and it happens constantly.

It happens because AI generates each piece in isolation. Even if you described the data shape perfectly, the AI might rename a field, nest it differently, or wrap it in an extra layer. The backend returns `{ data: { temperature: 22 } }` but the frontend reads `response.temperature` without unwrapping `data`.

### Debug the seam

The fix is a specific workflow:

1. **Check the network request.** Open browser DevTools, go to the Network tab, and look at the actual response from each API call. What JSON does the backend really return?

2. **Compare to what the frontend expects.** Look at the component code. What fields does it try to access? `data.temperature`? `response.data.temperature`? `weather.temp`?

3. **Show AI both sides.** When they don't match, your prompt should include both the actual response and the expected shape:

> My backend GET /api/weather returns:
> ```json
> { "current_weather": { "temperature": 22, "windspeed": 10, "weathercode": 0 } }
> ```
>
> But my WeatherCard component expects `data.temperature` directly on the response object. Fix the component to correctly access the nested data, OR fix the backend to flatten the response. Your choice — just make them match.

That last part — "your choice, just make them match" — is intentional. Sometimes the right fix is in the backend, sometimes the frontend. Let the AI decide the simpler fix, or specify which side to change if you have a preference.

## Do

### Part 1: Verify the connection

1. **Start both servers** — backend on port 3001, frontend dev server on its port.

2. **Open the dashboard** in your browser and open DevTools (F12 or Cmd+Shift+I).

3. **Check the Network tab.** Click on each fetch request to `/api/weather`, `/api/github`, `/api/news`. For each one:
   - Does the request succeed (200 status)?
   - What does the response body look like?
   - Does it match what the component expects?

### Part 2: Fix mismatches

If any card isn't rendering data correctly:

1. **Identify the gap.** Copy the actual response JSON and compare it to the component code. Where does it diverge?

2. **Prompt with both sides.** Show the AI the actual API response and the component code that's trying to use it. Ask it to fix the mismatch.

3. **Test again.** Reload the dashboard and confirm the card renders correctly.

Common issues to watch for:
- **CORS errors** — the backend needs CORS enabled for the frontend's origin. Check the console for "blocked by CORS policy" messages.
- **Nested data** — the backend wraps the response in an extra object (`{ data: ... }`) that the frontend doesn't expect.
- **Field name mismatches** — `windspeed` vs `wind_speed`, `html_url` vs `htmlUrl`.
- **Array vs object** — the frontend expects an array but gets an object with an array inside it.

### Part 3: Verify everything works together

With all mismatches fixed, confirm:

```bash
# Backend is serving data
curl http://localhost:3001/api/weather
curl http://localhost:3001/api/github
curl http://localhost:3001/api/news
```

Then check the browser: all three cards should render real data. If external APIs are down, you should see the fallback data — that's the fallbacks from Session 1 doing their job.

### Checkpoint

Open `lesson-05/checkpoints/checkpoint-03/CHECKPOINT.md` and confirm your integration meets the checklist.

## Reflect

- Did your backend and frontend connect cleanly on the first try, or did you need to fix mismatches? If there were mismatches, where did they happen?
- "Debug the seam" is a diagnostic skill: look at what one side sends and what the other side expects. How is that different from debugging a single component?
- Showing the AI both sides of a mismatch — the actual response and the expected shape — is more effective than saying "it doesn't work." Why?

---

**Prompting pattern: "Debug the seam"**

When two AI-generated components don't connect, don't just say "it's broken." Check the actual data flowing between them. Copy the real response from one side and the code that consumes it on the other. Show both to the AI in one prompt. The fix is almost always a small shape mismatch — a nested field, a renamed key, a missing wrapper. AI fixes these instantly when it can see both sides.

*Next: [Session 4 — Ship It](session-04.md)*
