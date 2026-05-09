"""
Ask the user to type in a password.

Count how many characters are in the password.

Check the count:
If it's less than 1, say it's "Invalid".
If it's less than 6, say it's "Weak".
If it's more than 6 but 10 or less, say it's "Medium".
If it's more than 10, say it's "Strong".

Show the strength result to the user.

"""


def check_password_strength():
    password = input("Enter your password: ")
    length = len(password)
    
    if length < 1:
        strength = "Invalid"
    elif length < 6:
        strength = "Weak"
    elif 6 < length <= 10:
        strength = "Medium"
    elif length > 10:
        strength = "Strong"
    else:
        strength = "Weak/Medium Boundary" 
        
    print(f"Password strength: {strength}")

check_password_strength()
