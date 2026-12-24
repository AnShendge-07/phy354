import matplotlib.pyplot as plt
import numpy as np
import pathlib
filename = pathlib.Path(__file__).parent / "data"/ "millikan.txt"
data = np.loadtxt(filename)
Ex = 0  
Ey = 0
Exx = 0
Exy = 0
#for i in range(len(data)):
 #   Ex += data[i, 0] 
  #  Ey += data[i, 1]
   # Exx += data[i, 0] ** 2
    #Exy += data[i, 0] * data[i, 1]
#Exy/= len(data)
#Ex /= len(data)
#Ey /= len(data)
#Exx /= len(data)
m = 244443298548601.375 #(Exy - Ex * Ey) / (Exx - Ex ** 2)
c = -829360839010734.500 #Exx * Ey - Ex * Exy / (Exx - Ex ** 2)
arr = np.zeros(len(data))
for i in range(len(data)):
    arr[i] = m * data[i, 0] + c
print(f"Slope: {m:.3f}, Intercept: {c:.3f}")
print(f"Planck's Constant: {(m/ 1.6 * 10**(-19))}")
plt.figure()
plt.plot(data[:, 0], arr, 'o-', label='Data')
plt.xlabel('Frequency')
plt.ylabel('Stopping Voltage')
plt.title('Photoelectric Effect')
plt.legend()
plt.show()
print(1/(244443298548601.375/ 1.6 * 10**(-19)))