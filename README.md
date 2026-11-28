# PDE Project

**Option pricing & calibration engine in Python, from Monte Carlo to PDE solvers to scientific ML.**

> Personal project by an MSc student in Mathematical Modelling & Computation (DTU).
> Status: 🚧 Phase 0 — SDEs & Monte Carlo.

## Roadmap

| Phase | Topic | Status |
|---|---|---|
| 0 | SDEs & Monte Carlo: GBM, Black–Scholes, variance reduction, Greeks, Heston MC | 🚧 |
| 1 | PDE solvers: Black–Scholes FD (explicit / implicit / Crank–Nicolson), American options (PSOR), Heston ADI | ⏳ |
| 2 | Calibration to market data: implied volatility surface, Heston calibration | ⏳ |
| 3 | Scientific ML: neural surrogate pricer, PINNs, benchmark vs classical methods | ⏳ |

Details in [`docs/ROADMAP.md`](docs/ROADMAP.md).
Milestones: [`docs/ROADMAP.md#milestones`](docs/ROADMAP.md#milestones).

## Quick start

```bash
uv sync                       # create the environment and install dependencies
uv run pytest -m "not slow"   # run the fast tests
```

## Design principles
- **Verified numerics**: every method is tested against an analytic solution, a parity relation,
  or an empirical order-of-convergence study.
- **Reproducible**: explicit random generators, pinned environment (`uv.lock`), CI on every push.
- **Documented math**: derivations live in [`docs/math/`](docs/math/).

## How I use Claude Code in this project
This repository is also an experiment in *AI-assisted learning*. The `.claude/` folder contains:

- **`CLAUDE.md`**: project conventions and an *adaptive-tutoring* contract: I write the core
  numerics, Claude handles plumbing and reviews.
- **A custom output style** (`quant-tutor`) that leaves `TODO(human)` markers for the key parts.
- **Subagents**: `math-reviewer` (checks derivations & schemes), `test-engineer` (convergence tests),
  `examiner` (quizzes me on what I just built), `git-mentor` (teaches Git/GitHub workflow).
- **Skills**: `/start-session`, `/convergence-study`, `/journal`, `/git-step`.
- **Hooks**: auto-format & lint after each edit. Git write commands are denied to Claude, so I type them myself.

My learning journal is in [`docs/journal/`](docs/journal/).

## License
MIT
