---
name: convergence-study
description: Run an empirical order-of-convergence study for a numerical method (Monte Carlo in N, finite differences in dt/dS) - error vs resolution, log-log plot, fitted order p, comparison with theory. Use after implementing or changing a numerical method.
argument-hint: "<function or method to study>"
---

# Convergence study

Target: $ARGUMENTS

1. **Identify** the method, its resolution parameter ($N$ paths, $\Delta t$, $\Delta S$, $M$ grid points)
   and the **theoretical order** $p$ (e.g. MC: $p=\tfrac12$ in $N$; explicit FD: $\mathcal{O}(\Delta t + \Delta S^2)$;
   Crank–Nicolson: $\mathcal{O}(\Delta t^2 + \Delta S^2)$). State it to the human and ask them to confirm
   *why* that is the order before continuing.
2. **Reference solution**: the analytic formula if available (`pdeproject.analytic`), otherwise a
   Richardson-style comparison with a much finer run. Say which one you use.
3. **Experiment**: write a script `notebooks/convergence_<method>.py` (or a notebook) that
   - uses at least 5 resolutions in geometric progression,
   - for FD refines $\Delta t$ and $\Delta S$ together in a way that isolates the order you want,
   - for MC averages over a few seeds or reports the standard error.
4. **Fit** $\log(\text{err}) = \log C + p \log h$ with `np.polyfit` and report $\hat p$.
5. **Plot** error vs resolution on log-log axes with a reference slope line; save to `figures/`.
6. **Interpret** (English, 3–5 lines): does $\hat p$ match theory? If not, list likely causes
   (non-smooth payoff at $K$, boundary truncation, time-step restriction, round-off floor).
7. Suggest adding a `@pytest.mark.slow` regression test asserting $|\hat p - p| < 0.1$
   (delegate to the `test-engineer` agent if the human agrees).
