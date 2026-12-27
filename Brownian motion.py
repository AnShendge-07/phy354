import numpy as np
import matplotlib.pyplot as plt
L = 101
Nsteps = 1000000
i = L//2
j = L//2
i_hist = np.zeros(Nsteps + 1, dtype = int)
j_hist = np.zeros(Nsteps + 1, dtype = int)
i_hist[0] = i
j_hist[0] = j
dir = [(0,1), (0,-1), (1,0), (-1,0)]
for step in range(1,Nsteps + 1):
    while True:
        di, dj = dir[np.random.randint(0,4)]
        ni = i + di
        nj = j + dj
        if 0 <= ni < L and 0 <= nj < L:
            i, j = ni, nj
            break
    i_hist[step] = i
    j_hist[step] = j
plt.figure(figsize=(10, 10))
plt.plot(i_hist, j_hist, linewidth=0.5, alpha=0.6)
plt.plot(L // 2, L // 2, "ro", markersize=5, label="Start (50, 50)")
plt.xlim(0, L - 1)
plt.ylim(0, L - 1)
plt.xlabel("i")
plt.ylabel("j")
plt.title(f"2D Brownian Motion ({Nsteps:,} steps on {L}x{L} lattice)") 
plt.legend()
plt.gca().set_aspect("equal")
plt.tight_layout()
plt.show()