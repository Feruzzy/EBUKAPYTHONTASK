"""
Ask the user to type in the father's current age (a number between 1 and 80).

Ask the user to type in the son's current age (a number between 1 and 80).

Save these two numbers as 'father_age' and 'son_age'.

To find when the father is twice as old as the son, use the formula: Difference = Father's Age - (2 * Son's Age).

Because the question asks for the number of years (regardless of past or future) and says the answer is always 0 or higher, take the 'absolute value' of the difference.

Show the final number to the user.
"""




def calculate_age_difference():
    try:
        father_age = int(input("Enter current father's age (1-80): "))
        son_age = int(input("Enter current son's age (1-80): "))
        if 1 <= father_age <= 80 and 1 <= son_age <= 80:
            years = abs(father_age - (2 * son_age))
            print(f"The number of years is: {years}")
        else:
            print("Please enter ages between 1 and 80.")
    except ValueError:
        print("Invalid input. Please enter whole numbers.")

calculate_age_difference()
