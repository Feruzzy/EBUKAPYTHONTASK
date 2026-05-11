fib = [0, 1]

for i in range(2, 20):
    fib.append(fib[-1] + fib[-2])

print(f"First 20 Fibonacci: {fib}")
