import numpy as np
from matplotlib import pyplot as plt

rng = np.random.default_rng(seed=42)


def Brownian_Motion_iterative(T, step_size, initial_value=0):
    """ "
    Generate a brownian motion:
    - T: total time
    - step_size: requested time step; the actual step is dt = T/n with n = round(T/step_size)

    Returns n + 1 grid points t_0 = 0, ..., t_n = T (n steps of size dt).
    """
    n = max(1, round(T / step_size))  # number of steps; round, not floor (0.3/0.1 = 2.999...)
    dt = T / n  # exact step so that the grid ends at T
    x = np.linspace(0, T, n + 1)  # n steps need n + 1 points
    y = np.zeros(n + 1)
    y[0] = initial_value
    for i in range(1, n + 1):
        z = rng.standard_normal()
        y[i] = y[i - 1] + np.sqrt(dt) * z

    return x, y


x, y = Brownian_Motion_iterative(10, 0.01, 0)
plt.plot(x, y)
plt.show()


for _ in range(20):
    x, y = Brownian_Motion_iterative(10, 0.01, 0)
    plt.plot(x, y)
plt.show()
