import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
file_path = Path(__file__).parent /"data" / "sunspots.txt"
data = np.loadtxt(file_path)
month = data[:1000, 0]
sunspots = data[:1000, 1]
#running avg
r = 5
runn_avg = np.zeros(len(sunspots)- 2*r)
month_avg = month[r:-r]
for i in range(r, len(sunspots)-r):
    runn_avg[i-r] = np.mean(sunspots[i-r:i+r+1])/r
plt.figure(figsize=(10, 4))
plt.plot(month_avg, runn_avg, linewidth=0.8)
plt.xlabel('Year')
plt.ylabel('Sunspot Number')
plt.title('Sunspot Activity Over Time')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()