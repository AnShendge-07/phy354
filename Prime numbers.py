import numpy as np
import time
def prime_numbers(n):
    primes = [2,3]
    for num in range(4, 10001, 1):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes
start = time.perf_counter()
print(f"Prime numbers between 1 and 10000 are: {prime_numbers(10000)}")
end = time.perf_counter()
print(f"Time taken: {end - start} seconds")