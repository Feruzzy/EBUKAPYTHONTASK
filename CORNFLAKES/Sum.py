def calculate_sum_of_multiple():
    total = 0

    for number in range(10, 20_000, 10):
        total = total + number

    return total

print(calculate_sum_of_multiple())
