def divisible(n):
    if n % 5 == 0 and n % 11 == 0:
        return "Divisible by both"
    else:
        return "Not divisible by both"

print(divisible(55))