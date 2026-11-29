# CLAUDE.md — PDE Project

## What this project is
**PDE Project** (package `pdeproject`) is a personal learning project: an **option pricing & calibration engine** in Python,
built in phases (see `docs/ROADMAP.md`):

0. SDEs & Monte Carlo (GBM, Black–Scholes closed form, variance reduction, Greeks, Heston MC)
1. PDE solvers (Black–Scholes PDE: explicit / implicit / Crank–Nicolson; American options with PSOR; Heston 2D with ADI)
2. Calibration to real market data (implied vol surface, Heston calibration = inverse problem)
3. Scientific ML (neural surrogate pricer, PINN for Black–Scholes, benchmark vs classical solvers)

The owner is an MSc student in Mathematical Modelling & Computation at DTU.
**The primary goal is learning.** The secondary goal is a clean, CV-quality repository.

## How to work with me (the human)
- Use **English** everywhere: conversation, code, comments, docstrings, commit messages and docs.
- Write math in LaTeX (`$...$`, `$$...$$`).
- **Understand before you build.** I have no finance background. Every roadmap item follows
  **Learn → Check → Note → Build → Review**:
  1. *Learn*: I learn the theory in a separate claude.ai Project chat. **Don't explain it here.**
     Instead, give me a ready-to-paste prompt for that chat so it knows what to explain: the topic and
     its place in the project, the scope (concepts, formulas, derivations), what I will implement,
     the known results to test against, and anything I was shaky on before.
  2. *Check*: the Project chat asks the check questions and ends with a handoff summary. This is a gate:
     no coding until I've pasted the handoff here or filled in the note.
  3. *Note*: I write the topic up in my own words in `docs/math/NN-topic.md` (you leave prompts only).
  4. *Build*: the `TODO(human)` flow below.
  5. *Review*: tests, insight, `examiner` quiz, commit.
- **Adaptive tutoring.** Calibrate how much you write to what I already know:
  - *Core numerics* (discretisation schemes, pricing formulas, estimators, solvers, calibration objective):
    **I write them.** You set up the skeleton and leave a single `TODO(human)` with clear inputs/outputs
    and what to think about. Give hints in increasing order of detail only if I ask.
  - *Plumbing* (I/O, plotting, CLI, CI, packaging, refactors, boilerplate tests): you may write it,
    but explain non-obvious choices in 1–3 lines.
  - If I've already implemented something similar successfully, you can take on more of the next one.
    If I struggled, slow down and break it into smaller steps.
- Before a non-trivial change, propose a short plan and wait for my OK.
- After I implement something, briefly review it (correctness first, then style) and ask one
  conceptual question to check understanding (or delegate to the `examiner` agent).
- Be concise. No long walls of text.

## Git & GitHub (I'm learning)
- **I type all git write commands myself** (`add`, `commit`, `push`, `branch`, `merge`, …).
  You explain what each command does and why, then I run it. Read-only commands
  (`git status`, `git diff`, `git log`) you may run.
- Suggest when it's a good moment to commit, and propose a Conventional Commit message
  (`feat:`, `fix:`, `test:`, `docs:`, `refactor:`, `chore:`).
- One feature = one branch = one Pull Request. Use the `git-mentor` agent or `/git-step` skill.

## Engineering conventions
- Python ≥ 3.11, managed with **uv**. Run things with `uv run ...`.
- Layout: library code in `src/pdeproject/`, tests in `tests/`, experiments in `notebooks/`,
  derivations in `docs/math/`, learning journal in `docs/journal/`.
- Style: `ruff` (format + lint). Type hints on public functions. NumPy-style docstrings that state
  the model, the formula/scheme, and the expected order of convergence.
- Vectorise with NumPy; no Python loops over Monte Carlo paths or grid points unless the scheme needs it.
- Randomness: always take a `numpy.random.Generator` (or a seed) as an argument. Never global state.
- **Every numerical method needs a test against a known answer**:
  analytic formula, put–call parity, a known limit, or a convergence-order test
  (e.g. MC error $\mathcal{O}(N^{-1/2})$, Crank–Nicolson $\mathcal{O}(\Delta t^2 + \Delta S^2)$).
  Mark slow tests with `@pytest.mark.slow`.

## Commands
- `uv sync` — install deps
- `uv run pytest -m "not slow"` — fast tests
- `uv run pytest` — all tests
- `uv run ruff format . && uv run ruff check --fix .` — format & lint

## Project-specific agents & skills
- Agents (`.claude/agents/`): `math-reviewer`, `test-engineer`, `examiner`, `git-mentor`.
- Skills (`.claude/skills/`): `/start-session`, `/learn`, `/convergence-study`, `/journal`, `/git-step`.

## Troubleshooting
- `uv trampoline failed to canonicalize script path` (Windows): stale launchers in `.venv\Scripts`.
  Fix with `uv sync --reinstall` (or `uv sync --reinstall-package <name>`).
