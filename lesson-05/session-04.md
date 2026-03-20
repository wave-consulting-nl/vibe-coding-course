# Session 4: Ship It

## Read

### Polish is where AI shines

Your dashboard works. Data flows from APIs through your backend to your frontend. The architecture is sound. Now comes the part that AI handles better than almost anything else: **polish.**

Loading states, error messages, hover effects, responsive breakpoints, transition animations — these are well-understood patterns with thousands of examples in AI training data. You don't need to describe them precisely. A prompt like "add a loading spinner and error state to each card" produces good results because there's very little ambiguity in what that means.

This is the opposite of architecture. Architecture requires your decisions — the AI can't know what endpoints you want or how your data should flow. But "make the cards look better on mobile" or "add a fade-in when data loads"? The AI knows exactly what to do.

Use this to your advantage. Save your detailed, spec-heavy prompts for structural decisions. Use quick, casual prompts for polish. That's efficient vibe coding — invest your precision where it matters.

### One last prompt

> Add polish to my dashboard:
>
> - Loading state: show a subtle pulsing placeholder in each card while data is fetching
> - Error state: if a fetch fails, show a friendly message like "Couldn't load weather data" instead of a blank card
> - Responsive: cards should stack vertically on screens under 768px wide
> - Add a header with the title "My Dashboard" and today's date
> - Smooth fade-in transition when card data loads

Notice how casual that is compared to the backend prompt in Session 1. For polish, you don't need to specify every CSS property. The AI will pick reasonable defaults, and you can iterate visually — "make the fade slower," "use a darker background for the error state."

## Do

### Part 1: Add polish

1. **Send a polish prompt** to your AI. Use the example above or write your own. Focus on:
   - Loading states
   - Error handling (what happens when a fetch fails?)
   - Responsive layout
   - Any visual improvements you want

2. **Apply the changes and check the browser.** Resize the window to test responsive behavior. Temporarily stop the backend to see error states. Reload to see loading states.

3. **Iterate visually.** If something looks off, tell the AI what to change. "The loading placeholder is too bright." "The error message should be centered." "Add more spacing between cards." Quick, specific feedback — just like Lesson 3.

### Part 2: Challenge

You've built a three-card dashboard. Now extend it. Pick one (or invent your own):

- **Quotes card** — add a GET /api/quotes endpoint that fetches from a public quotes API (or returns a hardcoded array of quotes). Build a QuotesCard component to display a random quote.
- **Crypto card** — add a GET /api/crypto endpoint that fetches cryptocurrency prices from a public API. Build a CryptoCard component.
- **Settings panel** — add a panel that lets the user choose their city for weather (pass latitude/longitude to the backend) or their GitHub username for repos.
- **Your idea** — whatever you want. Add a data source, add a feature, make it yours.

For the challenge, practice the full workflow:
1. Decompose — what needs to change in the backend? The frontend? Both?
2. Prompt the backend change first, test it with curl.
3. Prompt the frontend change, referencing the backend's response shape.
4. Debug the seam if they don't connect.

That's every pattern from this lesson in one feature.

## Reflect

### Lesson 5 Retrospective

You just built a full-stack application — a Node/Express backend and a React frontend — by orchestrating AI across multiple components. No boilerplate templates, no copy-pasting from tutorials. You described what you wanted, piece by piece, and assembled the results into a working whole.

Step back and look at what you actually did:

- **Decomposed** the project into backend, frontend, integration, and polish
- **Prompted** each piece with the right level of detail for the task
- **Referenced** the backend's API shape when building the frontend
- **Debugged** the seam between components by comparing actual vs expected data
- **Polished** with quick, casual prompts for well-known UI patterns

That's the complete vibe coding workflow for real projects.

### The Five Prompting Patterns

Across all five lessons, you've learned a pattern for each stage of working with AI:

1. **"Describe the what, not the how"** (Lesson 1) — Tell the AI what you want the code to do, not how to write it. Clear intent produces better code than step-by-step instructions.

2. **"Feed back what you see"** (Lesson 2) — When AI output doesn't work, give it the exact error message, the exact wrong behavior. Specific feedback gets specific fixes.

3. **"Iterate visually"** (Lesson 3) — For UI work, describe what you see and what you want to change. Quick feedback loops beat long specifications. Let the back-and-forth refine the result.

4. **"Write a spec, not a wish"** (Lesson 4) — For structured projects, specify your architecture: tech stack, data model, endpoint behavior, constraints. The more decisions you make upfront, the less correcting you do later.

5. **"Decompose before prompting"** (Lesson 5) — For multi-component projects, break the work into focused pieces. Prompt for each one separately. Reference what you've already built. Debug the seams between components.

These aren't five separate skills — they're one workflow at different scales. Small task? Describe the what. Unfamiliar territory? Feed back errors. Visual work? Iterate quickly. Bigger project? Write a spec. Multi-component system? Decompose and connect.

### What vibe coding actually is

Vibe coding isn't about getting AI to write code for you. It's about **thinking clearly enough to direct AI effectively.** The prompting patterns are really thinking patterns:

- **Decomposition** — breaking problems into pieces the AI (and you) can reason about
- **Specificity** — knowing when to be precise and when to be casual
- **Verification** — always checking AI output against your intent
- **Iteration** — treating the first output as a draft, not a final answer

The AI handles the syntax, the boilerplate, the patterns it's seen a million times. You handle the decisions, the architecture, the "what are we actually building." That division of labor is what makes vibe coding productive.

You started this course writing a single prompt for a Python script. You're ending it orchestrating a full-stack application across multiple AI conversations. The tool didn't change — your skill at directing it did.

---

**Prompting pattern: "Polish is AI's strength"**

Loading states, error handling, responsive layouts, visual tweaks — these are well-known patterns with low ambiguity. AI handles them well with casual prompts. Save your detailed, precise prompts for architectural decisions where the AI needs your guidance. For polish, just describe what you want and iterate on the result.
