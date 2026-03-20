# Session 1: Scaffolding with AI

## Read

### UI changes the game

In Lessons 1 and 2, you built CLI tools. You typed commands, read text output, and verified by comparing strings. That feedback loop was: run it, read the terminal, decide if it's right.

UI work is different. You can *see* the output. You open a browser and the result is right there — layout, spacing, colors, the whole thing. This changes how you prompt, how you evaluate, and how you iterate. Instead of describing logic and data flow, you're describing a visual result. Instead of reading error messages, you're looking at a screen and saying "that's not what I wanted."

This lesson builds an **interactive markdown editor with live preview** in React. Left pane: you type markdown. Right pane: rendered HTML updates in real time. By the end, it'll have syntax highlighting, responsive layout, and polish.

But first, you need something on screen.

### Describing visual results

CLI prompts describe behavior: "take a filename, process it, print output." UI prompts describe what you want to *see*:

> Create a React app with Vite. Single page with a textarea on the left half and an output div on the right half, side by side. Whatever I type in the textarea should appear in the output div. Minimal clean CSS.

Notice what this prompt does. It doesn't say "use flexbox" or "set the width to 50%." It paints a picture — two panes, side by side, text flowing from one to the other. The AI picks the implementation. You evaluate the visual result.

This is the first pattern for UI vibe coding: **describe the visual result, not the CSS.** You'll refine from there.

## Do

1. **Create a project directory** and prompt your AI to scaffold the app:

> Create a React app with Vite. Single page with a textarea on the left half and an output div on the right half, side by side. Whatever I type in the textarea should appear in the output div. Minimal clean CSS. No TypeScript.

Adapt this to your own words. The key elements: React + Vite, two-pane layout, live text mirroring, clean styling.

2. **Install and run it:**

```bash
cd markdown-editor
npm install
npm run dev
```

3. **Open it in your browser.** You should see two panes side by side. Type in the left one — text should appear in the right one instantly.

4. **Evaluate what you see.** This is the new skill. Look at the browser and ask yourself:
   - Are the panes actually side by side?
   - Does typing in the textarea update the right pane in real time?
   - Is the layout roughly 50/50?
   - Does it look clean, or is there obvious styling weirdness?

If something's off, describe what you see to the AI:

> The two panes are stacked vertically instead of side by side. I want them next to each other, each taking half the screen width.

Or:

> The textarea is tiny — it's only a few lines tall. I want it to fill the full height of the left pane.

You're not debugging code. You're describing what's on screen. That's the feedback loop for UI work.

### Checkpoint

Open `lesson-03/checkpoints/checkpoint-01/CHECKPOINT.md` and confirm your app meets the checklist.

## Reflect

- How did it feel to prompt for a visual result instead of logic?
- Did the AI get the layout right on the first try, or did you need to adjust?
- When something looked wrong, was it easy to describe the problem by just saying what you saw?

You have a working React app in the browser. You described what you wanted to see, the AI built it, and you evaluated visually. No React tutorial needed. No CSS documentation. Just a picture in your head and the words to describe it.

---

**Prompting pattern: "Describe the visual result"**

For UI work, paint the picture of what you want to see. "Two panes side by side, each taking half the screen" is better than "use display: flex with two 50% width children." Describe the outcome, not the implementation. The AI knows CSS better than you want to.

*Next: [Session 2 — The Visual Feedback Loop](session-02.md)*
