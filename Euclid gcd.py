import numpy as np
def euclid_gcd(a, b):
    while b:
        a, b = b, a % b
    return a
print(f"GCD of 108 and 192 is: {euclid_gcd(108, 192)}")