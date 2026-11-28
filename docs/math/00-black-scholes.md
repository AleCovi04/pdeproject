# 00: Black–Scholes

> Write this yourself, in your own words. Claude's `math-reviewer` agent can check it.

## 0. Intuition
TODO(human), in your own words:
- What is a European call / put? Write their payoffs at $T$.
- What do $S, K, T, r, \sigma$ mean? Which one can't be observed directly?
- Why does a higher $\sigma$ make the call more valuable?

## 1. Model
Under the risk-neutral measure $\mathbb{Q}$:
$$dS_t = r S_t\,dt + \sigma S_t\,dW_t^{\mathbb{Q}}$$

## 2. Exact solution (Itô's lemma on $\ln S_t$)
TODO(human): derive $S_T = S_0 \exp\big((r - \tfrac12\sigma^2)T + \sigma W_T\big)$.

## 3. The Black–Scholes PDE
TODO(human): sketch the delta-hedging argument leading to
$$\partial_t V + \tfrac12\sigma^2 S^2 \partial_{SS} V + rS\,\partial_S V - rV = 0, \qquad V(S,T) = (S-K)^+.$$

## 4. Closed form
TODO(human): $C = S\Phi(d_1) - Ke^{-rT}\Phi(d_2)$, definition of $d_{1,2}$, and the limit $T \to 0$.

## 5. Put–call parity
TODO(human): why $C - P = S - Ke^{-rT}$ holds *model-independently*.
