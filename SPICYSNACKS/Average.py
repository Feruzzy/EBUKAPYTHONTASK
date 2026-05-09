"""
Ask the user for three different scores (between 0 and 100).

Add the three scores together and divide by 3 to get the average.

Check the average against these rules:
If it's 90 to 100, the grade is 'A'.
If it's 80 up to (but not including) 90, the grade is 'B'.
If it's 70 up to 80, the grade is 'C'.
If it's 60 up to 70, the grade is 'D'.

If it's below 60, the grade is 'F'.

Show the user the letter grade.
"""



def get_letter_grade():
    first_score = float(input("Enter first score: "))
    second_score = float(input("Enter second score: "))
    third_score = float(input("Enter third score: "))
    
    average = (first_score + second_score + third_score) / 3
    
    if 90 <= average <= 100:
        grade = 'A'
    elif 80 <= average < 90:
        grade = 'B'
    elif 70 <= average < 80:
        grade = 'C'
    elif 60 <= average < 70:
        grade = 'D'
    else:
        grade = 'F'
        
    print(f"Average: {average:.2f}, Grade: {grade}")

get_letter_grade()
