---
name: learn
description: Teach the background of a topic BEFORE any code is written - primer (intuition, parameters, model, key derivation, sanity checks), 2-3 gated check questions with grading, then prompts for the human's own notes in docs/math/. Use at the start of every roadmap item, whenever a new concept appears, or when the human says "I don't understand" / "I need background".
argument-hint: "<topic, e.g. black-scholes, monte-carlo, crank-nicolson>"
---

# Learn (understand before you build)

Topic: $ARGUMENTS

## 0. Calibrate depth
- Read `docs/math/` (is there already a note on this topic?) and the latest `docs/journal/` entry
  (look at "Concepts to revisit").
- **New topic** → full primer (step 1).
- **Already covered and understood** → 5-line recap, then go straight to the check questions (step 2).
- **Previously shaky** → re-explain exactly the shaky part, then the check questions.

## 1. Primer (in chat, English, math in LaTeX)
Assume an applied-math MSc student: strong in calculus, linear algebra, probability and numerics, but
**no finance background**. Use this structure, with short headings and no wall of text:
1. **The problem**: what real question this answers and why anyone cares (one concrete example).
2. **Objects & parameters**: a table with symbol, name, meaning and typical value.
3. **The model / method**: the key equation(s).
4. **Where the result comes from**: a sketch of the derivation (the key step, not every line).
5. **How to read the result**: the intuition for each term.
6. **Sanity checks**: limits, special cases and signs you can verify in your head.
7. **Where it fits in the project**: which code and tests use it, and what it will be compared against.

## 2. Check questions (gate)
- Ask **2–3 questions**: at least one **hand calculation** with concrete numbers and one **"why"** question.
  Then STOP and wait for the answers.
- Grade each answer ✅ / 🟡 / ❌ with a 1–2 line explanation. Re-explain anything 🟡/❌ and, if needed,
  ask one follow-up question.
- **No `TODO(human)` and no "your turn to implement" until the gate is passed.**

## 3. Notes (in the human's own words)
- Create or extend `docs/math/NN-<topic>.md` with **section headings and one-line prompts only**
  (e.g. "In your own words: what does $\Phi(d_2)$ mean?"). Never write the content for them.
- The human fills it in (now or before the PR). Offer the `math-reviewer` agent to check it.

## 4. Hand over to Build
Summarise in one line what they now know, then continue with the normal `TODO(human)` flow
from the output style.
