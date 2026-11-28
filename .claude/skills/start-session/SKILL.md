---
name: start-session
description: Start a work session on PDE Project - reviews roadmap, last journal entry and git state, then proposes a focused goal for today. Use at the beginning of every work session or when the human asks "what are we doing today?".
---

# Start session

1. Read `docs/ROADMAP.md` and find the first unchecked item of the current phase.
2. Read the most recent file in `docs/journal/` (if any): what was done, open questions, next step.
3. Check the repo state (read-only): `git status`, `git branch --show-current`, `git log --oneline -5`.
   If there are uncommitted changes, mention them first.
4. Run the fast tests: `uv run pytest -m "not slow" -q`. Report pass/xfail/fail in one line.
   (If it fails with "uv trampoline failed to canonicalize script path", run `uv sync --reinstall`.)
5. Check whether `docs/math/` already covers today's concept, and read the journal's "Concepts to revisit".
6. Ask the human how much time they have today (if not stated).
7. Propose **one** session goal sized to the time available, in this format (English):

   **🎯 Today's goal:** …
   **📖 Learn phase (~20–30% of the time):** topic for `/learn`, full primer or recap, and the note file in `docs/math/`
   **📚 Key idea:** … (one line, with the key formula in LaTeX)
   **🧑‍💻 What you write:** … (after the check questions are passed)
   **🤖 What I do:** …
   **✅ Done when:** … (a test that passes or a plot that shows something)
   **🌿 Branch:** `feat/...` — remind the human how to create it (they type the command).

Wait for confirmation, then start with the learn phase (`/learn <topic>`), not with code.
