"""Black–Scholes closed-form prices for European options.

Model (risk-neutral measure):
    dS_t = r S_t dt + sigma S_t dW_t

These formulas are the *ground truth* that every numerical method in this
project (Monte Carlo, finite differences, neural surrogates) is tested against.
"""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike
from scipy.stats import norm  # noqa: F401  (you will need norm.cdf)


def bs_call(S: ArrayLike, K: ArrayLike, T: float, r: float, sigma: float) -> np.ndarray:
    r"""Price of a European call under Black–Scholes.

    .. math::
        C = S\,\Phi(d_1) - K e^{-rT}\,\Phi(d_2), \qquad
        d_{1,2} = \frac{\ln(S/K) + (r \pm \tfrac12\sigma^2)T}{\sigma\sqrt{T}}

    Parameters
    ----------
    S : spot price(s), K : strike(s), T : maturity in years,
    r : continuously compounded risk-free rate, sigma : volatility.

    Returns
    -------
    np.ndarray
        Call price(s), broadcast over ``S`` and ``K``.
    """
    # TODO(human): implement the formula above, vectorised over S and K.
    #   - Convert inputs with np.asarray(..., dtype=float).
    #   - Think: what should happen as T -> 0? (You don't need to handle it yet,
    #     but write down the limit in docs/math/00-black-scholes.md.)
    raise NotImplementedError


def bs_put(S: ArrayLike, K: ArrayLike, T: float, r: float, sigma: float) -> np.ndarray:
    r"""Price of a European put under Black–Scholes.

    Hint: you can either use the closed form with :math:`\Phi(-d_1), \Phi(-d_2)`
    or put–call parity :math:`C - P = S - K e^{-rT}`. Which one is better for testing?
    """
    # TODO(human): implement (and decide whether to reuse bs_call).
    raise NotImplementedError
