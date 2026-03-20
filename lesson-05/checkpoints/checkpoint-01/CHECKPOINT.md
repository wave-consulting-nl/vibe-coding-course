# Checkpoint 1 — Backend Serves Data

Your Express server must be running and all three API endpoints must return valid JSON.

## Checklist

- [ ] **Server starts on port 3001** — running `node server.js` prints a message and the process does not exit
- [ ] **`/api/weather` returns JSON** — GET request returns an object with at least `temperature`, `conditions`, and `location` keys
- [ ] **`/api/github` returns JSON** — GET request returns an array where each item has at least `name` and `stars` keys
- [ ] **`/api/news` returns JSON** — GET request returns an array where each item has at least `title` and `url` keys

## How to verify

Run the automated verifier by passing the path to your backend folder:

```bash
python verify.py path/to/your/backend
```

The script will start your server, hit all three endpoints, and report pass/fail for each check.

## Files required in your backend directory

- `server.js` — Express server with three routes
- `package.json` — lists `express` and `cors` as dependencies
- `fallback-data.js` — static data used when external APIs are unavailable

## Notes

- Make sure you have run `npm install` inside your backend directory before running the verifier.
- The verifier runs your server on **port 3002** to avoid conflicts with any existing process on 3001.
- If a test fails, check the terminal output from the verifier for the actual response received.
