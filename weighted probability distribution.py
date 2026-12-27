import numpy as np
def p(x):
    return 1/(2*(x ** 2))
def f(x):
    return (x ** (-0.5))/((np.exp(x)) + 1)
N = 10000
g_vals = 1.0 / (np.exp(((np.random.random(size=N))**2)) + 1.0)
I = 2.0 * np.mean(g_vals)
print(f"Estimated integral: {I:.6f}")