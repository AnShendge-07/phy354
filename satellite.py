import numpy as np
G = 6.67e-11      # m^3 kg^-1 s^-2
M = 5.97e24       # kg (Earth's mass)
R = 6.371e6       # m (Earth's radius)
def alt(T):
    h = ((G*M*T**2)/(4*np.pi**2))**(1/3) - R
    return h
T_in = float(input("enter T in seconds: "))
print(f"The altitude of the satellite is {alt(T_in):.2f} meters.")