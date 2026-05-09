"""
Ask the user for the first number.

Ask the user for the second number.

Ask the user to pick an operator like +, -, *, or /.

If they chose '+', add the numbers.

If they chose '-', subtract the second from the first.

If they chose '*', multiply them.

If they chose '/', divide the first by the second.

Show the result to the user.
"""


def simple_calculator():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operator = input("Enter operator (+, -, *, /): ")
    
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        result = num1 / num2 if num2 != 0 else "Error (Divide by zero)"
    else:
        result = "Invalid operator"
        
    print(f"Result: {result}")

simple_calculator()
