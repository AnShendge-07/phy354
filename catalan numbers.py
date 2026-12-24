import time
def Catalan_number(n):
    if n == 0:
        return 1
    else:
        return (2 * (2 * n - 1) * Catalan_number(n - 1)) // (n + 1)
start = time.perf_counter()
print(f"Catalan number for n={100} is {Catalan_number(100)}")
end = time.perf_counter()
print(f"Time taken: {end - start:.12f} seconds")