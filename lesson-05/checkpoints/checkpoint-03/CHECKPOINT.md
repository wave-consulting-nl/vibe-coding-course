# Checkpoint 3 — Connected

Your frontend must fetch live data from the Express backend. Both servers need to be running at the same time.

## Checklist

- [ ] **Cards show real data from the backend** — the cards are no longer showing placeholder text; they display actual values fetched from `localhost:3001`
- [ ] **Weather card shows temperature** — a numeric temperature (e.g. "72°F") is visible on the Weather card
- [ ] **GitHub card shows a repo list** — at least one repository name is displayed on the GitHub card
- [ ] **News card shows story titles** — at least one story headline is displayed on the News card

## How to verify

1. Start the backend (in one terminal):
   ```bash
   cd your-backend-directory
   npm install
   node server.js
   ```
2. Start the frontend (in another terminal):
   ```bash
   cd your-frontend-directory
   npm install
   npm run dev
   ```
3. Open `http://localhost:5173` and confirm all checklist items above are true.

## Notes

- If the backend is not running you will see error messages in the cards instead of data — that is expected behaviour and will be polished in Checkpoint 4.
- Each component should call `fetch("http://localhost:3001/api/<endpoint>")` inside a `useEffect`.
- See `reference/` for the full connected implementation.
