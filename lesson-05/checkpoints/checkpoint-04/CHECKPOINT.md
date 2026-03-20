# Checkpoint 4 — Polished

The complete dashboard: loading states, graceful error handling, responsive layout, and auto-refresh.

## Checklist

- [ ] **Loading indicator shows while fetching** — each card displays a spinner (or visible loading message) between when the page loads and when data arrives
- [ ] **Error state shows if backend is down** — if the backend is not running (or returns an error), each card shows a clear error message rather than a blank card or a crash
- [ ] **Layout is responsive on mobile** — at narrow viewport widths (below ~580 px) cards stack vertically instead of sitting side by side

## How to verify

1. Start the backend and frontend as in Checkpoint 3.
2. **Loading state** — open DevTools → Network tab → set throttling to "Slow 3G", then hard-refresh the page. You should see spinners before the data loads.
3. **Error state** — stop the backend server, then refresh the page. Each card should show an error message.
4. **Responsive layout** — open DevTools → toggle device toolbar → set width to 375 px. Cards should be stacked in a single column.

## Notes

- The reference implementation matches `lesson-05/solution/frontend/` exactly.
- Key additions over Checkpoint 3:
  - `useState` tracks `loading` as a separate boolean (not inferred from data being null).
  - Error messages use a styled `.error` div with a warning icon.
  - CSS media queries handle two breakpoints: `max-width: 900px` (2 columns) and `max-width: 580px` (1 column).
  - `App.jsx` uses a `refreshKey` state with `setInterval` to auto-refresh cards every 5 minutes.
  - A cleanup function (`cancelled = true`) prevents setting state on unmounted components.
