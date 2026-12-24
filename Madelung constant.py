import numpy as np
def Madelung_constant(L):
    M = 0
    for i in range(-L, L + 1):
        for j in range(-L, L + 1):
            for k in range(-L, L + 1):
                if (i, j, k) != (0, 0, 0):
                    M += ((-1) ** (i + j + k)) / ((i ** 2 + j ** 2 + k ** 2) ** 0.5)
    return M
print(f"Madelung constant for L=100 is {np.abs(Madelung_constant(100)):.3f}")