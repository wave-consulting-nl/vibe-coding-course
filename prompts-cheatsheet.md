# Vibe Coding — Prompts Cheatsheet

A cross-lesson reference card of every prompting pattern from the course. Bookmark this and keep it open while you build.

---

## Getting Started

**Describe the what, not the how**
Tell AI what you want the code to do, not how to implement it. Let it choose the approach.
> "I need a function that takes a list of orders and returns the top 3 customers by total spend."

*Lesson 1*

---

**State your expertise level**
Declaring what you don't know gets you simpler code with more explanatory comments.
> "I don't know Go — add comments explaining what each section does and avoid advanced patterns."

*Lesson 2*

---

**Write a spec, not a wish**
Structured prompts with explicit tech choices produce more consistent, predictable output than vague requests.
> "Build a login form using React and Tailwind. Use controlled inputs, validate on submit, show inline errors. No third-party form libraries."

*Lesson 4*

---

## Debugging

**Be specific about what's wrong**
Point to the exact issue rather than vague complaints. AI can't fix what it can't locate.
> "The `calculateTotal` function returns `NaN` when any item has a `null` price. It should treat null as 0."

*Lesson 1*

---

**Feed back errors verbatim**
Paste the exact error message, not a paraphrase. Context is lost the moment you reword it.
> "I'm getting this error: `TypeError: Cannot read properties of undefined (reading 'map')` at line 42 of CartList.jsx"

*Lesson 2*

---

**Describe expected vs actual**
The most effective debugging format. Tells AI precisely where reality diverged from intent.
> "Expected: clicking Submit saves the form and redirects to /dashboard. Actual: the page reloads but stays on /form and nothing is saved."

*Lesson 2*

---

**Verify, don't trust**
After AI gives you a solution, test it against edge cases. Don't assume it works because it looks right.
> "Now test this with an empty array, a single item, and duplicate values."

*Lesson 1*

---

## UI & Visual Work

**Describe the visual result**
For UI changes, paint the picture of what you want to see on screen. Skip the implementation details.
> "I want a card with a soft drop shadow, 16px padding, rounded corners, and a thin left border in brand blue."

*Lesson 3*

---

**Narrate what you see**
Describe the actual rendered state, not a vague complaint about rendering.
> "The heading shows but the bullet list below it is missing — the page just ends after the `<h2>`."

*Lesson 3*

---

**Iterate visually, one change at a time**
Asking for multiple UI changes at once leads to drift and hard-to-review diffs. Stack small wins.
> "Just adjust the button spacing for now — don't touch the typography or colors."

*Lesson 3*

---

## Architecture & Design

**Follow existing patterns**
Reference what's already in the codebase so AI stays consistent rather than introducing new conventions.
> "Look at how `UserCard` is structured — build `ProductCard` the same way, same file layout, same prop pattern."

*Lesson 4*

---

**Constrain the output**
Explicit rules beat vague quality requests. Tell AI what it must not do, not just what it should do.
> "No inline styles. No new npm packages. Keep it under 60 lines. Export a named function, not a default."

*Lesson 4*

---

**Decompose before prompting**
Break your project into AI-sized pieces before you start prompting. One coherent chunk per session.
> Before prompting: map out the pieces — auth flow, data model, API routes, UI components — then tackle each separately.

*Lesson 5*

---

## Integration

**Reference what exists**
Tell AI about existing code, APIs, or data structures it needs to integrate with. It can't assume context it hasn't seen.
> "Here's the API response shape from `/api/orders`. Write a hook that fetches this and exposes `orders`, `loading`, and `error`."

*Lesson 5*

---

**Debug the seam**
When two components or systems don't connect properly, show AI both sides at once so it can see the mismatch.
> "Here's the data the API returns and here's the component consuming it — they're not connecting. What's wrong?"

*Lesson 5*

---

**Polish is AI's strength**
Loading states, error handling, empty states, and CSS tweaks are exactly what AI does well. Lean into it.
> "Add a skeleton loader while data fetches, an error banner if the request fails, and an empty state message if the list is empty."

*Lesson 5*

---

## Quick Reference

| Pattern | Category | Lesson |
|---------|----------|--------|
| Describe the what, not the how | Getting Started | 1 |
| State your expertise level | Getting Started | 2 |
| Write a spec, not a wish | Getting Started | 4 |
| Be specific about what's wrong | Debugging | 1 |
| Feed back errors verbatim | Debugging | 2 |
| Describe expected vs actual | Debugging | 2 |
| Verify, don't trust | Debugging | 1 |
| Describe the visual result | UI & Visual | 3 |
| Narrate what you see | UI & Visual | 3 |
| Iterate visually, one change at a time | UI & Visual | 3 |
| Follow existing patterns | Architecture | 4 |
| Constrain the output | Architecture | 4 |
| Decompose before prompting | Architecture | 5 |
| Reference what exists | Integration | 5 |
| Debug the seam | Integration | 5 |
| Polish is AI's strength | Integration | 5 |
