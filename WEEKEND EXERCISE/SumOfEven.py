number_string = "123456"
even_sum = 0


for digit in number_string:
    d = int(digit) 
    if d % 2 == 0:
        even_sum = even_sum + d

print("Sum of even digits:", even_sum)














