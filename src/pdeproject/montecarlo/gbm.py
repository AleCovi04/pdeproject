"""Geometric Brownian motion: exact simulation and Monte Carlo pricing.

Under the risk-neutral measure
    dS_t = r S_t dt + sigma S_t dW_t
has the exact solution
    S_T = S_0 exp((r - sigma^2/2) T + sigma sqrt(T) Z),   Z ~ N(0, 1).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class MCResult:
    """A Monte Carlo estimate with its standard error.

    A 95% confidence interval is ``price ± 1.96 * std_error``.
    """

    price: float
    std_error: float
    n_paths: int


def simulate_terminal(
    S0: float, T: float, r: float, sigma: float, n_paths: int, rng: np.random.Generator
) -> np.ndarray:
    """Sample ``n_paths`` values of S_T exactly (no time discretisation needed)."""
    # TODO(human): one line with rng.standard_normal(n_paths).
    raise NotImplementedError


def mc_european_call(
    S0: float,
    K: float,
    T: float,
    r: float,
    sigma: float,
    n_paths: int,
    rng: np.random.Generator,
) -> MCResult:
    r"""Plain Monte Carlo price of a European call.

    .. math::
        C \approx e^{-rT}\,\frac{1}{N}\sum_{i=1}^{N} (S_T^{(i)} - K)^+

    The standard error is :math:`\hat\sigma_{\text{payoff}} e^{-rT} / \sqrt{N}`,
    so the error should decay as :math:`\mathcal{O}(N^{-1/2})`.
    """
    # TODO(human): simulate, compute discounted payoffs, return MCResult.
    #   Think: use ddof=1 in the sample std. Why?
    raise NotImplementedError
