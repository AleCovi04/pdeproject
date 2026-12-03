# Roadmap

Tick items as they are completed (the `/journal` skill does it for you).
Each item = one branch = one Pull Request.
Each item follows **Learn → Check → Note → Build → Review**: `/learn <topic>` first, with notes in `docs/math/`, then code.

## Milestones

| # | Milestone | Deliverable (what I can show) | Status (⏳/🚧/✅) |
|---|---|---|---|
| M1 | Repo live & verified | Public GitHub repo, green CI, Black–Scholes closed form + MC pricer; log-log plot of MC error vs $N$ with slope $\approx -1/2$ | 🚧 |
| M2 | Phase 0 report | Notebook with variance-reduction table (antithetic, control variates), Greeks comparison (bump, pathwise, likelihood ratio vs analytic), Heston smile from MC; blog post #1 | ⏳ |
| M3 | PDE solver | Crank–Nicolson convergence plot $\mathcal{O}(\Delta t^2 + \Delta S^2)$; GIF of explicit scheme instability; American put early-exercise boundary | ⏳ |
| M4 | v1.0 release | Heston benchmark ADI vs MC vs semi-analytic (accuracy & runtime); docs site on GitHub Pages; tagged v1.0 | ⏳ |
| M5 | Real market data | Implied-vol surface (3D), calibrated Heston fit with error metrics, parameter stability over time; blog post #2 | ⏳ |
| M6 | SciML & showcase | Neural surrogate giving $\times 100$–$1000$ faster calibration with accuracy table; PINN vs Crank–Nicolson; interactive Streamlit pricing/calibration app; short technical report (PDF) | ⏳ |

Key CV milestones: M1, M4, M6.

## Phase 0: SDEs & Monte Carlo
- [x] Setup: environment with `uv`, first commit, GitHub repo, CI green
- [ ] Black–Scholes closed form: `bs_call`, `bs_put` + tests (reference values, put–call parity)
- [ ] Derivation notes: `docs/math/00-black-scholes.md` (Itô's lemma → BS PDE → formula, sketch)
- [ ] GBM exact simulation + plain MC pricer with standard error
- [ ] Convergence study: MC error $\mathcal{O}(N^{-1/2})$ (`/convergence-study`)
- [ ] Variance reduction: antithetic variates, control variates; compare variance reduction factor
- [ ] Greeks: finite differences (bump & reprice), pathwise, likelihood ratio; compare with analytic $\Delta, \Gamma, \mathcal{V}$
- [ ] Euler–Maruyama vs Milstein for GBM: strong & weak order
- [ ] Heston model: MC with full-truncation Euler; sanity checks vs Black–Scholes as $\xi \to 0$
- [ ] Notebook "Phase 0 results" + README update

## Phase 1: PDE solvers
- [ ] Black–Scholes PDE in log-space; domain truncation & boundary conditions
- [ ] Explicit scheme; observe instability; stability condition
- [ ] Implicit & Crank–Nicolson ($\theta$-scheme), tridiagonal solver; Rannacher smoothing
- [ ] Convergence study $\mathcal{O}(\Delta t^2 + \Delta S^2)$
- [ ] American put: PSOR / penalty method; early-exercise boundary plot
- [ ] Heston PDE (2D) with ADI (Douglas / Craig–Sneyd); compare with Heston MC and the semi-analytic formula
- [ ] Benchmark table: MC vs FD (accuracy vs runtime)

## Phase 2: Calibration to market data
- [ ] Download option chains, clean data, compute implied volatility (root finding)
- [ ] Implied volatility surface plot
- [ ] Heston semi-analytic pricing via characteristic function (Fourier / COS method)
- [ ] Calibration: least squares on prices or implied vols; identifiability discussion
- [ ] Stability of calibrated parameters over time

## Phase 3: Scientific ML
- [ ] Neural network surrogate for the Heston pricer (generate data with your own solvers)
- [ ] Fast calibration with the surrogate; speed/accuracy trade-off
- [ ] PINN for the Black–Scholes PDE; compare with Crank–Nicolson
- [ ] (Optional) Deep hedging
- [ ] Final write-up / blog post
