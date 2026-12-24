import numpy as np
def convert_to_polar(x, y):
    r = (x**2 + y**2)**0.5
    theta = np.arctan2(y, x)
    return r, theta
xc = float(input("Enter x-coordinate: "))
yc = float(input("Enter y-coordinate: "))
print(f"the polar coordinates are = {convert_to_polar(xc, yc)}")