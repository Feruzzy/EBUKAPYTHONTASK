def multiples_of_three():
    numbers = []    

    for number in range(3, 46, 3):
        numbers.append(number)
        
    return numbers

print(multiples_of_three(), end=" ")
