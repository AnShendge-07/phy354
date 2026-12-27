import numpy as np
import matplotlib.pyplot as plt

Ni = 10000
Tt = 20000
dt = 1
tau_Bi213 = 46 * 60
tau_Tl209 = 2.2 * 60
tau_Pb209 = 3.3 * 60
p_Bi213 = 1 - 2 ** (-dt / tau_Bi213)
p_Tl209 = 1 - 2 ** (-dt / tau_Tl209)
p_Pb209 = 1 - 2 ** (-dt / tau_Pb209)
n_Bi213 = Ni
n_Tl209 = 0
n_Pb209 = 0
n_Bi209 = 0
t_points = np.arange(0, Tt + 1, int(dt))
Bi213_hist = np.zeros(len(t_points), dtype=int)
Tl209_hist = np.zeros(len(t_points), dtype=int)
Pb209_hist = np.zeros(len(t_points), dtype=int)
Bi209_hist = np.zeros(len(t_points), dtype=int)
for step in range(len(t_points)):
    Bi213_hist[step] = n_Bi213
    Tl209_hist[step] = n_Tl209
    Pb209_hist[step] = n_Pb209
    Bi209_hist[step] = n_Bi209

    decayed_Pb = 0
    for _ in range(n_Pb209):
        if np.random.random() < p_Pb209:
            decayed_Pb += 1
    n_Pb209 -= decayed_Pb
    n_Bi209 += decayed_Pb

    decayed_Tl = 0
    for _ in range(n_Tl209):
        if np.random.random() < p_Tl209:
            decayed_Tl += 1
    n_Tl209 -= decayed_Tl
    n_Pb209 += decayed_Tl

    Tlt = 0
    Pbt = 0
    for _ in range(n_Bi213):
        if np.random.random() < p_Bi213:
            if np.random.random() < 0.0209:
                Tlt += 1
            else:
                Pbt += 1
    n_Bi213 -= (Tlt + Pbt)
    n_Tl209 += Tlt
    n_Pb209 += Pbt

plt.plot(t_points, Bi209_hist, "red", label="209Bi")
plt.plot(t_points, Tl209_hist, "green", label="209Tl")
plt.plot(t_points, Pb209_hist, "blue", label="209Pb")
plt.plot(t_points, Bi213_hist, "yellow", label="213Bi")
plt.xlabel("Time (s)")
plt.ylabel("Number of atoms")
plt.legend()
plt.show()
