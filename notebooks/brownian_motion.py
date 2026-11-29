import numpy as np
from matplotlib import pyplot as plt

rng = np.random.default_rng(seed=42)


def Brownian_Motion_iterative(T, step_size, initial_value=0):
    """ "
    Generate a brownian motion:
    - T: total time
    - step_size: total number of steps is T/step_size

    """
    n = int(np.floor(T / step_size))

    print(n)

    x = np.linspace(0, T, n)
    y = np.zeros(n)
    y[0] = initial_value
    for i in range(1, n):
        z = rng.standard_normal()
        y[i] = y[i - 1] + np.sqrt(step_size) * z

    return x, y


x, y = Brownian_Motion_iterative(10, 0.01, 0)
plt.plot(x, y)
plt.show()


for _ in range(20):
    x, y = Brownian_Motion_iterative(10, 0.01, 0)
    plt.plot(x, y)
plt.show()
