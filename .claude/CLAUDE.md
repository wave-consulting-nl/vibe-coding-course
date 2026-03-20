# Vibe Coding Course — Project Overview

A 5-lesson course teaching developers the AI-assisted (vibe) coding workflow. Learners start with a simple Python CLI script and progress to a full-stack web application, picking up the Read/Do/Reflect habit at each stage.

## Tech Stack

| Lesson | Stack |
|--------|-------|
| 1 | Python |
| 2 | Go |
| 3 | React + Vite |
| 4 | Python (FastAPI / SQLite) |
| 5 | Node/Express backend + React/Vite frontend |

## Directory Structure

```
vibe_course/
├── lesson-01/
│   ├── session-01.md          # Teaching content (Read/Do/Reflect)
│   ├── session-02.md
│   ├── session-03.md
│   ├── checkpoints/
│   │   ├── checkpoint-01/
│   │   │   ├── CHECKPOINT.md  # Checklist the learner works through
│   │   │   ├── verify.py      # Automated verification script
│   │   │   └── reference/     # Reference code for this stage
│   │   ├── checkpoint-02/
│   │   └── checkpoint-03/
│   └── solution/              # Complete reference implementation
├── lesson-02/ … lesson-05/    # Same shape as lesson-01
├── BRIEF.md
├── README.md
└── SETUP.md
```

## Conventions

### Session format
- Each lesson has 3 session files (`session-01.md` … `session-03.md`).
- Sessions follow a **Read / Do / Reflect** cycle, targeting ~15–20 min each.

### Checkpoint structure
Every checkpoint directory contains:
- `CHECKPOINT.md` — human-readable checklist the learner uses to self-assess.
- `verify.py` — automated verification script (present in all lessons **except** Lesson 3, which has visual-only checkpoints).
- `reference/` — the codebase at that exact stage of the solution.

### verify.py contract
- Takes the path to the learner's code as its first positional argument.
- Exits `0` on full pass, `1` on any failure.
- Prints `[PASS]` / `[FAIL]` per check, then a final summary line.

#### Behaviour by lesson
| Lesson | verify.py behaviour |
|--------|---------------------|
| 1 | Runs the learner's `dupfinder.py` against temp dirs; tests CLI output |
| 2 | Builds and runs the learner's Go CLI; tests output against test data |
| 3 | No `verify.py` — checkpoints are visual / browser-based |
| 4 | Starts the learner's Python server, runs HTTP tests, then terminates it |
| 5 | Starts the learner's Node/Express backend, runs HTTP tests, then terminates it |

## Running Verification

```bash
# Lesson 1 — Python CLI
python lesson-01/checkpoints/checkpoint-01/verify.py lesson-01/solution/dupfinder.py
python lesson-01/checkpoints/checkpoint-02/verify.py lesson-01/solution/dupfinder.py
python lesson-01/checkpoints/checkpoint-03/verify.py lesson-01/solution/dupfinder.py

# Lesson 2 — Go CLI (requires Go installed)
python lesson-02/checkpoints/checkpoint-01/verify.py lesson-02/solution/

# Lesson 4 — Python server (requires dependencies installed)
python lesson-04/checkpoints/checkpoint-01/verify.py lesson-04/solution/

# Lesson 5 — Node/Express backend (requires Node + npm install)
python lesson-05/checkpoints/checkpoint-01/verify.py lesson-05/solution/backend/
```

> Lesson 3 checkpoints have no `verify.py`; assessment is done visually in the browser.
