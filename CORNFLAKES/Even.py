def even():
    numbers = []    

    for number in range(2, 100, 2):
        numbers.append(number)
        
    return numbers

print(even(), end=" ")
