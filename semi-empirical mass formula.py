a1 = 15.67
a2 = 17.23
a3 = 0.75
a4 = 93.2
def binding_energy(A, Z):
    if A % 2 != 0:
        B = a1*A - a2*A**(2/3) - a3*Z**2/A**(1/3) - a4*(A-2*Z)**2/A
        return B, B/A
    else:
            if Z % 2 == 0:
                B = a1*A - a2*A**(2/3) - a3*Z**2/A**(1/3) - a4*(A-2*Z)**2/A + 12/A**(1/2)
                return B, B/A
            else:
                B = a1*A - a2*A**(2/3) - a3*Z**2/A**(1/3) - a4*(A-2*Z)**2/A - 12/A**(1/2)
                return B, B/A
def stable_A(Z):
    B_stable = float('-inf')
    for A in range(Z, 3*Z+1):
        B_per_A = binding_energy(A, Z)[1]
        if B_per_A > B_stable:
            B_stable = B_per_A
    return B_stable, A
print(f"most stable binding energy is {stable_A(1)[0]} MeV and z={stable_A(1)[1]}")