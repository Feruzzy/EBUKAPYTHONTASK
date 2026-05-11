number_string = "123456"
odd_sum = 0

for digit in number_string:
    d = int(digit) 
    if d % 2 == 1:
        odd_sum = odd_sum + d


print("Sum of odd digits:", odd_sum)
