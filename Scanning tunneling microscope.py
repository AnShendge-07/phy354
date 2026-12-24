import matplotlib.pyplot as plt
import numpy as np
import pathlib
file_path = pathlib.Path(__file__).parent / "data" / "stm.txt"
data = np.loadtxt(file_path)
print("shape of data:", data.shape)
plt.figure()
plt.imshow(data, cmap="viridis", interpolation="nearest", origin="lower")
plt.colorbar()
plt.xlabel("x position")
plt.ylabel("y position")
plt.tight_layout()
plt.show()