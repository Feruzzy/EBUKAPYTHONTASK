a = int(input("Enter an integer a: "))
b = int(input("Enter an integer b: "))
c = int(input("Enter an integer c: "))

largest_number = a
if largest_number < b:
    largest_number = b
if largest_number < c:
    largest_number = c
    
print(largest_number)


