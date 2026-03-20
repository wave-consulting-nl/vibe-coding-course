# Session 3: Polish and Challenge

## Read

### The tedious stuff is easy now

Your markdown editor works. It renders headings, lists, code blocks. But it probably looks like a homework project. That's fine — polish is where AI really shines.

Think about what visual polish usually involves: syntax highlighting libraries, responsive CSS breakpoints, theme variables, hover states, transitions. These aren't conceptually hard. They're just *tedious.* You know what you want — "code blocks should have syntax highlighting" — but the implementation involves picking a library, importing it, configuring it, writing the CSS integration. Thirty minutes of docs and Stack Overflow for something you can describe in one sentence.

Vibe coding inverts this. The tedious stuff becomes the easiest stuff. You describe the visual result, the AI handles the wiring. One prompt, check the browser, move on.

### One change at a time

The temptation with polish is to ask for everything at once: "Add syntax highlighting, make it responsive, add a dark theme, put a toolbar at the top, and show a word count." Don't. You'll get a massive diff that's hard to evaluate, and if one thing is wrong you won't know which change broke it.

Instead: **one visual change per prompt.** Check it. Then ask for the next one. Each round is small enough to evaluate at a glance.

## Do

### Part 1: Syntax highlighting

Ask your AI to add code syntax highlighting:

> Add syntax highlighting to code blocks in the preview pane using highlight.js. Code blocks should have a subtle background color and syntax-colored text.

Check the browser with a code block in your markdown:

````markdown
```javascript
function greet(name) {
  return `Hello, ${name}!`;
}
```
````

Do the code blocks look highlighted? If not, describe what you see and iterate.

### Part 2: Responsive layout

> Make the layout responsive. On screens under 768px wide, stack the editor and preview vertically instead of side by side. The editor should come first, then the preview below it.

Open your browser's dev tools and toggle the device toolbar (or just resize the window narrow). Does the layout stack? Does it look right at both sizes?

### Part 3: One more round of polish

Pick one of these (or make up your own):

> Add a header bar at the top with the title "Markdown Editor" and a subtle bottom border.

> Add a subtle border between the editor and preview panes, and give the editor a slightly different background color.

> When the editor is empty, show placeholder text in the preview pane: "Start typing markdown to see a live preview..."

Each one is a single prompt. Check the result. Iterate if needed.

### Checkpoint

Open `lesson-03/checkpoints/checkpoint-03/CHECKPOINT.md` and confirm your app meets the checklist.

### Challenge

You've been following prompts. Now build a feature on your own. Pick one (or invent something):

- **Toolbar** — add bold/italic/heading buttons above the editor that insert markdown syntax at the cursor position
- **Word count** — show a live word and character count below the editor
- **Export to HTML** — add a button that copies the rendered HTML to the clipboard or downloads it as a file
- **Theme switcher** — toggle between light and dark themes

No guidance. Write the prompt, evaluate the result, iterate. You've got the patterns.

## Reflect

This is the end of Lesson 3. You built a markdown editor with live preview, syntax highlighting, and responsive layout — in React, using AI to do the heavy lifting.

**How is UI vibe coding different from CLI vibe coding?**

The feedback loop is visual. In Lessons 1 and 2, you verified by reading terminal output and comparing strings. Here, you verified by *looking at a screen.* Your prompts described what you wanted to see, and your feedback described the gap between what you saw and what you expected.

The patterns shifted too. CLI prompts describe behavior: "take this input, produce this output." UI prompts paint pictures: "two panes side by side, headings larger than body text, code blocks with gray backgrounds." You're working in a different language — the language of visual description — but the workflow is the same: describe, evaluate, iterate.

**Three patterns from this lesson:**

1. **Describe the visual result** — paint the picture of what you want to see. Let the AI pick the implementation.
2. **Narrate what you see** — when something's off, describe specifically what works and what doesn't. Your eyes are the debugger.
3. **Iterate visually, one change at a time** — ask for one thing, check the browser, then ask for the next. Small rounds are easier to evaluate than big rewrites.

**The takeaway:** UI work is where vibe coding feels most natural. You see the output, you describe the delta, the AI adjusts. The feedback loop is fast, visual, and intuitive. The tedious parts — CSS, library integration, responsive breakpoints — become the easy parts.

---

**Prompting pattern: "Iterate visually, one change at a time"**

When polishing UI, resist the urge to ask for five changes at once. Each prompt should produce one visible change you can evaluate in the browser. If it looks right, move on. If it doesn't, you know exactly which change to fix. Small iterations beat big rewrites.

*Next: [Lesson 4 — Let AI Handle the Boring Parts](../lesson-04/session-01.md)*
