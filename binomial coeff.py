def factorial(f):
    if f == 0:
        return 1
    else:
        return f * factorial(f - 1)
def morehead(x):
    F = 0
    for i in range(x, 101):
        F += binomial_coefficient(100, i)
    return F
def binomial_coefficient(n, k):
    return factorial(n) // (factorial(k) * factorial(n - k))
def Pascals_triangle(n):
    for i in range(2,n+1):
        for j in range(i + 1):
            print(binomial_coefficient(i, j), end=' ')
        print()
print(f"Pascals triangle for n={20} is:" )
print(f"the total probability that a coin tossed 100 times comes up heads exactly 60 times is= {binomial_coefficient(100, 60) * (0.5 ** 100)}")
print(f"the total probability that a coin tossed 100 times comes up heads  60 times or more is= {morehead(60) * (0.5 ** 100)}")