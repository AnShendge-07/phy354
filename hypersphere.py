import numpy as np
N = 1000000
d = 10
x = np.random.uniform(-1, 1, size=(N,d))
#y = np.random.uniform(-1, 1, size=N)
r = np.sum(x**2, axis = 1)
k = np.sum( r < 1)
I = (2**d/N)*k
print(I)