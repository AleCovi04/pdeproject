---
name: learn
description: Run the learn step BEFORE any code is written - write a ready-to-paste prompt for the claude.ai Project chat that teaches and checks the topic, then accept its handoff and create note prompts in docs/math/. Use at the start of every roadmap item, whenever a new concept appears, or when the human says "I don't understand" / "I need background".
argument-hint: "<topic, e.g. black-scholes, monte-carlo, crank-nicolson>"
---

# Learn (understand before you build)

Topic: $ARGUMENTS

The theory is taught in a separate claude.ai Project. **Don't explain the topic or ask check
questions in this chat.**

## 0. Gather context
- Read `docs/math/` (is there already a note on this topic?) and the latest `docs/journal/` entry
  (look at "Concepts to revisit").
- Read the roadmap item and the related code and tests in `src/` and `tests/`.

## 1. Write the prompt for the Project chat
Give one fenced block to paste. The Project chat can't see the repository, so make it self-contained:
1. **Topic** and where it fits in the project.
2. **Scope**: the concepts, formulas and derivations to explain, and what to leave out.
3. **Starting level**: what is already understood and what was shaky before.
4. **What will be implemented**: inputs, outputs and function signatures.
5. **Test targets**: the known results the code will be compared against.
6. **Check**: ask for 2–3 questions (at least one hand calculation and one "why"), graded, then a
   handoff summary when the human types "handoff".

Then STOP and wait. If the topic is already covered, ask for a short recap instead of a full lesson.

## 2. Gate
- Passed when the human pastes the handoff here or has filled in the note in `docs/math/`.
- If the handoff or note shows a mistake or a gap, point it out in a line or two and give a follow-up
  prompt for the Project chat.
- **No `TODO(human)` and no "your turn to implement" until the gate is passed.**

## 3. Notes (in the human's own words)
- Create or extend `docs/math/NN-<topic>.md` with **section headings and one-line prompts only**
  (e.g. "In your own words: what does $\Phi(d_2)$ mean?"). Never write the content for them.
- The human fills it in (now or before the PR). Offer the `math-reviewer` agent to check it.

## 4. Hand over to Build
State in one line what they are about to implement, then continue with the normal `TODO(human)` flow
from the output style.
