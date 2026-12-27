import numpy as np
def f(x):
    return (np.sin(1/(x * (2 - x)))) ** 2
a = 0
b = 2
N = 10000
A = 2
x_hm = np.random.uniform(1e-20,2 - 1e-20, size=N)
#y_hm = np.random.uniform(0, 1, size=N)
#k = np.sum(y_hm < f(x_hm))
#I_hm = (k/N) * A
#err_hm = np.sqrt(I_hm * (A - I_hm)) / np.sqrt(N)
#print(f"Hit-or-Miss: I = {I_hm:.5f} +/- {err_hm:.5f}")
fvals = f(x_hm)
fmean = np.mean(fvals)
fsmean = np.mean(fvals ** 2)
var = fsmean - fmean ** 2
I_mv = (b - a) * fmean
errmv = (b - a) * np.sqrt(var) / np.sqrt(N)
print(f"Mean Value: I = {I_mv:.5f} +/- {errmv:.5f}")