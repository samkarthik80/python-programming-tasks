def positive_sum(numbers):
    total = 0

    for num in numbers:
        if num > 0:
            total += num

    return total

print(positive_sum([10, -5, 20, -3, 15]))