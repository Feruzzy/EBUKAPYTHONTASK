def multiplication_table():
    count = int(input("Enter your number: "))

    for number in range(1, 11):
        result = count * number

        print(f"{count} x {number} = {result}")
        


multiplication_table()






