# Session 2: The Visual Feedback Loop

## Read

### From echo to rendering

Your editor mirrors text from left to right. That's a start, but it's not a markdown editor yet. The right pane should render the markdown as formatted HTML — headings, bold, lists, code blocks.

This session teaches the core UI vibe coding skill: **conversational refinement.** You look at the output, describe what's wrong or what you want changed, and iterate. This is where "vibe" coding really earns its name — you're working by feel, guided by what you see.

### Narrating what you see

In Lesson 2, the debugging pattern was "paste the error verbatim." UI work doesn't always give you error messages. Instead, you have a screen that doesn't look right. The skill is translating what you see into a useful prompt.

Bad:

> The markdown rendering is broken.

Good:

> The headings are rendering but lists aren't getting bullet points — they show up as plain text on separate lines.

The second prompt tells the AI *exactly* what's working and what isn't. "Broken" could mean anything. "Headings work, lists don't" narrows the problem to a specific piece of the rendering pipeline.

This is the pattern: **narrate what you see.** Describe the gap between what's on screen and what should be on screen. Be specific about what *does* work — that's just as useful as describing what doesn't.

## Do

### Part 1: Add markdown rendering

Ask your AI to add markdown parsing to the preview pane:

> Instead of showing raw text in the preview pane, render the markdown as formatted HTML. Use the `marked` library. Headings, bold, italic, lists, code blocks, and links should all render properly.

After the AI gives you the updated code:

```bash
npm install
npm run dev
```

Open the browser and type some markdown in the editor:

```markdown
# Hello World

This is **bold** and this is *italic*.

- Item one
- Item two
- Item three

Here's some `inline code` and a [link](https://example.com).
```

### Part 2: Iterate on what you see

Look at the preview pane. Does everything render correctly? Almost certainly, something will be off. Common issues:

- Lists render as plain text instead of bullet points
- Headings don't have any visual distinction from body text
- Code blocks aren't visually distinct
- The HTML renders as raw tags instead of formatted content

Whatever you see, describe it:

> The headings and bold text render correctly, but the bullet list shows up as a single paragraph with no bullets. The list items are on separate lines but there are no bullet points or indentation.

Or:

> The preview is showing raw HTML tags like `<h1>Hello</h1>` instead of rendering them as formatted headings.

Each time the AI sends back a fix, check the browser again. Describe what changed and what still needs work. This back-and-forth — look, describe, fix, look again — is the visual feedback loop. You might go through two or three rounds. That's normal. That's the workflow.

### Part 3: Style the preview

Once the markdown renders correctly, the preview pane probably looks plain. The HTML is there but it's using default browser styles. Ask for better styling:

> The markdown renders correctly now, but the preview pane uses default browser styling — everything looks the same size and there's no visual hierarchy. Add CSS to the preview so headings are larger, code blocks have a gray background, and there's reasonable spacing between elements.

Check the result. Iterate if needed.

### Checkpoint

Open `lesson-03/checkpoints/checkpoint-02/CHECKPOINT.md` and confirm your app meets the checklist.

## Reflect

- How many rounds of iteration did it take to get the markdown rendering right?
- When you described what you saw, did the AI fix the right thing?
- Did you ever give vague feedback ("it looks wrong") vs specific feedback ("headings work but lists don't")? Which got better results?
- How does this feedback loop compare to Lesson 2's error-message loop?

The visual feedback loop is the same *structure* as the error feedback loop — observe, describe, iterate — but the input is different. Instead of compiler errors, you're reading a screen. The skill is the same: accurate observation, clear description, let the AI handle the fix.

---

**Prompting pattern: "Narrate what you see"**

When UI output doesn't match what you want, describe specifically what *does* work and what *doesn't*. "The heading shows up but the bullet points are missing" gives the AI a precise target. "The markdown rendering is broken" gives it nothing. Your eyes are the debugger — report what they see.

*Next: [Session 3 — Polish and Challenge](session-03.md)*
