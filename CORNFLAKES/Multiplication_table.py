def multiplication_table():
    table = 1

    for number in range(1, 10):
        number_input = int(input(f"Enter your number {number}: "))
        table += 1

    print(table)


multiplication_table()

        
