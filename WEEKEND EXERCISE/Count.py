count = 12

print(f"Divisors of {count}:")


for number in range(1, count + 1):
    if count % number == 0:
        print(number)
