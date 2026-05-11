total_sum = 0
count = 0


for number in range(1, 101):
    total_sum = total_sum + number
    count = count + 1


average = total_sum / count
print("Average:", average)

