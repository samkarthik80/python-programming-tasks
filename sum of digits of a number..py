def sum_digits(n):
    total = 0

    for digit in str(abs(n)):
        total += int(digit)

    return total

print(sum_digits(1234))