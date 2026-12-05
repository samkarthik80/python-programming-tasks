def factorial(n):
    fact = 1

    if n < 0:
        return "Factorial not possible"
    else:
        for i in range(1, n + 1):
            fact *= i

    return fact

print(factorial(5))