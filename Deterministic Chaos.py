import matplotlib.pyplot as plt
import numpy as np
r = np.zeros(1001)
x = np.full(1001, 0.5)  # Initial condition
r[0]= 1
#x[0] = 0.5  # Initial condition
for i in range(1, 1001):
    r[i] = r[i-1] + 0.001
    x[i] = r[i]*x[i-1]*(1-x[i-1])
plt.plot(x)
plt.xlabel("Time")
plt.ylabel("Position")
plt.title("Deterministic Chaos")
plt.show()