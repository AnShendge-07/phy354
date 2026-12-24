import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(-2, 2, 100)
y = np.linspace(-2, 2, 100)
X, Y = np.meshgrid(x, y)
c = X + 1j*Y
z = np.zeros(c.shape, dtype=complex)
max_iter = 100
n = 0
mask = np.abs(z) < 2
while n < np.any(mask) and np.log(max_iter):
    z[mask] = z[mask]*z[mask] + c[mask]
    mask = np.abs(z) <= 2
    n += 1  
plt.imshow(np.angle(z), cmap='jet', extent=(-2, 2, -2, 2))
plt.colorbar(label='Phase')
plt.title('Mandelbrot Set')
plt.show()