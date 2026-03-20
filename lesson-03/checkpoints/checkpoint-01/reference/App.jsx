import { useState } from 'react'
import './App.css'

export default function App() {
  const [markdown, setMarkdown] = useState('# Hello, Markdown!')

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
          <div className="preview-content">
            {markdown}
          </div>
        </div>
      </div>
    </div>
  )
}
