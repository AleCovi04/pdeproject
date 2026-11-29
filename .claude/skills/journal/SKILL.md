---
name: journal
description: Write today's learning-journal entry in docs/journal/ - what was built, what was learned, mistakes, open questions, next step. Use at the end of a work session or when the human says "let's wrap up" / "write the journal".
---

# Learning journal entry

1. Look at what happened this session: `git log --oneline` since the last journal entry,
   `git diff --stat`, and the conversation.
2. Ask the human **two** short questions and wait for answers:
   - "What is the most important thing you understood today?"
   - "What was difficult, or is still unclear?"
3. Create `docs/journal/YYYY-MM-DD.md` (today's date) from `docs/journal/TEMPLATE.md`, filling it with:
   - the human's answers **in their own words** (lightly edited),
   - what was built (files, tests, figures),
   - mistakes made and how they were fixed (this is the most valuable part),
   - check questions answered 🟡/❌ and concepts to revisit (the next `/learn` recaps these),
   - next step (one line).
   Keep it short: max ~25 lines.
4. Tick completed items in `docs/ROADMAP.md`.
5. Remind the human to commit the journal entry (`docs: journal YYYY-MM-DD`); they type the command.
