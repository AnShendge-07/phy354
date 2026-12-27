import numpy as np
#a = np.random.randint(1,7)
#b = np.random.randint(1,7)
#print(a,b)
N = 1000000
c = 0
for i in range(N):
    a = np.random.randint(1,7)
    b = np.random.randint(1,7)
    if a == 6 and a == b:
        c += 1
print(c/N)