"""
Ask the user to type in a year (like 2024).

Check the rules for a leap year:
Rule A: Is the year divisible by 4?
Rule B: Is the year NOT divisible by 100?
Rule C: Is the year divisible by 400?

A year is a leap year if (Rule A AND Rule B) OR (Rule C).

If the conditions are met, tell the user "It is a leap year".

If not, tell them "It is not a leap year".
"""

def is_leap_year():
    try:
        year = int(input("Enter a year to check: "))
        
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            print(f"{year} is a leap year.")
        else:
            print(f"{year} is not a leap year.")
            
    except ValueError:
        print("Invalid input. Please enter a valid year number.")

is_leap_year()
