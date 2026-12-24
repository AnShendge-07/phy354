import matplotlib.pyplot as plt
import numpy as np
theta = np.linspace(0, 24*np.pi, 10000)
#x = 2*np.cos(theta) + np.cos(2*theta)
#y = 2*np.sin(theta) - np.sin(2*theta)
#x = theta**2*np.cos(theta)
#y = theta**2*np.sin(theta)
x = (np.exp(np.cos(theta)) - 2*np.cos(4*theta) + (np.sin(theta/12))**5)*np.cos(theta) 
y = (np.exp(np.cos(theta)) - 2*np.cos(4*theta) + (np.sin(theta/12))**5)*np.sin(theta) 
plt.axis('equal')
plt.plot(x, y, linewidth=0.8)
plt.show()