import { useState, useMemo } from 'react'
import { marked } from 'marked'
import hljs from 'highlight.js'
import './App.css'

// Configure marked to use highlight.js for syntax highlighting
marked.setOptions({
  highlight: function (code, lang) {
    if (lang && hljs.getLanguage(lang)) {
      try {
        return hljs.highlight(code, { language: lang }).value
      } catch (err) {
        // fall through to auto-detect
      }
    }
    try {
      return hljs.highlightAuto(code).value
    } catch (err) {
      return code
    }
  },
  breaks: true,
  gfm: true,
})

const DEFAULT_MARKDOWN = `# Welcome to the Markdown Editor

A **live preview** markdown editor built with React and [marked](https://marked.js.org/).

---

## Features

- Live preview updates on every keystroke
- Syntax highlighting for code blocks
- Support for *italic*, **bold**, and ~~strikethrough~~
- GitHub Flavored Markdown (GFM)

## Code Example

\`\`\`javascript
function greet(name) {
  const message = \`Hello, \${name}!\`
  console.log(message)
  return message
}

greet('World')
\`\`\`

## Python Example

\`\`\`python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print([fibonacci(i) for i in range(10)])
\`\`\`

## Blockquote

> "The best way to predict the future is to invent it."
> — Alan Kay

## Table

| Language   | Type       | Year |
|------------|------------|------|
| JavaScript | Dynamic    | 1995 |
| Python     | Dynamic    | 1991 |
| Rust       | Static     | 2010 |
| Go         | Static     | 2009 |

## Task List

- [x] Set up the React project
- [x] Add live markdown parsing
- [x] Add syntax highlighting
- [ ] Deploy to production
`

export default function App() {
  const [markdown, setMarkdown] = useState(DEFAULT_MARKDOWN)

  const renderedHTML = useMemo(() => {
    return marked(markdown)
  }, [markdown])

  return (
    <div className="app">
      <header className="app-header">
        <span className="app-header-icon">&#9998;</span>
        <h1>Markdown Editor</h1>
        <span className="app-header-badge">Live Preview</span>
      </header>

      <div className="editor-container">
        <div className="pane editor-pane">
          <div className="pane-header">
            <span className="pane-title">Editor</span>
            <span className="char-count">{markdown.length} chars</span>
          </div>
          <textarea
            className="editor-textarea"
            value={markdown}
            onChange={(e) => setMarkdown(e.target.value)}
            spellCheck={false}
            aria-label="Markdown input"
          />
        </div>

        <div className="pane preview-pane">
          <div className="pane-header">
            <span className="pane-title">Preview</span>
          </div>
          <div
            className="preview-content"
            dangerouslySetInnerHTML={{ __html: renderedHTML }}
          />
        </div>
      </div>
    </div>
  )
}
