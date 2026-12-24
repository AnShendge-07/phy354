import numpy as np
G =6.674 * (10 ** (-11))
M = 1.9891 * (10 ** 30)
def aphelion(v1, l1):
    b = -(2 * G * M)/(v1 * l1)
    c =-(v1 ** 2 - ((2 * G * M)/l1))
    r1 = (-b + (b ** 2 - 4 * c) ** 0.5)/2
    r2 = (-b - (b ** 2 - 4 * c) ** 0.5)/2
    return min(r1, r2), (v1 * (l1 / min(r1, r2)))
def orbital_period_Ecc(v1, l1):
    a = (l1 + aphelion(v1, l1)[1])/2
    b = (l1 * aphelion(v1, l1)[1]) ** 0.5
    T = (2 * np.pi * a * b )/(l1 * v1)
    e = (aphelion(v1, l1)[1] - l1) /(aphelion(v1, l1)[1] + l1)
    return T, e
print("Enter the initial velocity (in m/s) and distance from the sun (in m) of the planet:")
v1 = float(input("Initial velocity: "))
l1 = float(input("Distance from the sun: "))
r, l = aphelion(v1, l1)
print(f"Aphelion velocity: {r}")
print(f"Aphelion distance: {l}")
X = orbital_period_Ecc(v1, l1)
print(f"Orbital period: {X[0]}")
print(f"Eccentricity: {X[1]}")