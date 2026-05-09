weight_kg = int(input("Enter an integer weight: "))
height_meters = int(input("Enter an integer height: "))

bmi = weight_kg / (height_meters * height_meters)


if bmi < 18.5:
    print("Underweight")

elif bmi >= 18.5 and bmi <= 24.9:
    print("Normal")

elif bmi >= 25 and bmi <= 29.9:
    print("Overweight")

else:
    print("Obese") 
