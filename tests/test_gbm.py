"""Tests for GBM simulation and Monte Carlo pricing."""

import numpy as np
import pytest

from pdeproject.montecarlo.gbm import mc_european_call, simulate_terminal

todo = pytest.mark.xfail(raises=NotImplementedError, reason="TODO(human): not implemented yet")


@todo
def test_terminal_mean_is_forward():
    """Martingale check: E[S_T] = S_0 e^{rT} under the risk-neutral measure."""
    rng = np.random.default_rng(42)
    S0, T, r, sigma, n = 100.0, 1.0, 0.05, 0.2, 400_000
    ST = simulate_terminal(S0, T, r, sigma, n, rng)
    se = ST.std(ddof=1) / np.sqrt(n)
    assert abs(ST.mean() - S0 * np.exp(r * T)) < 4 * se


@todo
def test_mc_call_matches_closed_form():
    rng = np.random.default_rng(0)
    res = mc_european_call(100.0, 100.0, 1.0, 0.05, 0.2, 200_000, rng)
    exact = 10.450583572185565
    assert abs(res.price - exact) < 4 * res.std_error


@todo
@pytest.mark.slow
def test_mc_error_decays_like_inverse_sqrt_n():
    """Empirical order of convergence: std_error ~ C N^{-1/2}."""
    rng = np.random.default_rng(1)
    Ns = np.array([1_000, 4_000, 16_000, 64_000, 256_000])
    errs = [mc_european_call(100.0, 100.0, 1.0, 0.05, 0.2, int(N), rng).std_error for N in Ns]
    slope = np.polyfit(np.log(Ns), np.log(errs), 1)[0]
    assert slope == pytest.approx(-0.5, abs=0.05)
