"""Tests for the Black–Scholes closed form.

The ``xfail`` markers keep CI green until you implement the functions.
Once your implementation passes, REMOVE the markers: a test that can't fail is useless.
"""

import numpy as np
import pytest

from pdeproject.analytic import bs_call, bs_put

todo = pytest.mark.xfail(raises=NotImplementedError, reason="TODO(human): not implemented yet")

# Reference case: S=K=100, T=1, r=5%, sigma=20%  (textbook values)
REF = dict(S=100.0, K=100.0, T=1.0, r=0.05, sigma=0.2)


@todo
def test_call_reference_value():
    assert bs_call(**REF) == pytest.approx(10.450583572185565, rel=1e-10)


@todo
def test_put_reference_value():
    assert bs_put(**REF) == pytest.approx(5.573526022256971, rel=1e-10)


@todo
@pytest.mark.parametrize("K", [60.0, 90.0, 100.0, 110.0, 160.0])
def test_put_call_parity(K):
    S, T, r, sigma = 100.0, 0.7, 0.03, 0.35
    lhs = bs_call(S, K, T, r, sigma) - bs_put(S, K, T, r, sigma)
    rhs = S - K * np.exp(-r * T)
    assert lhs == pytest.approx(rhs, abs=1e-12)


@todo
def test_call_is_vectorised_and_monotone_in_spot():
    S = np.linspace(50, 150, 11)
    prices = bs_call(S, 100.0, 1.0, 0.05, 0.2)
    assert prices.shape == S.shape
    assert np.all(np.diff(prices) > 0)
