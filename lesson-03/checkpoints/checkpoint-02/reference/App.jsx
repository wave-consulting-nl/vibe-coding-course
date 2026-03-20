import { useState } from 'react'
import { marked } from 'marked'
import './App.css'

// Enable GitHub Flavored Markdown (tables, task lists, etc.)
marked.setOptions({
  breaks: true,
  gfm: true,
})

const DEFAULT_MARKDOWN = `# Welcome to the Markdown Editor

A **live preview** markdown editor built with React.

## Features

- Live preview updates on every keystroke
- Support for *italic*, **bold**, and ~~strikethrough~~
- GitHub Flavored Markdown (GFM)

## Blockquote

> "The best way to predict the future is to invent it."
> — Alan Kay
`

export default function App() {
  const [markdown, setMarkdown] = useState(DEFAULT_MARKDOWN)

  return (
    <div className="app">
      <div className="editor-container">
        <div className="editor-pane">
          <textarea
            className="editor-textarea"
            value={markdown}
            onChange={(e) => setMarkdown(e.target.value)}
          />
        </div>

        <div className="preview-pane">
          <div
            className="preview-content"
            dangerouslySetInnerHTML={{ __html: marked(markdown) }}
          />
        </div>
      </div>
    </div>
  )
}
