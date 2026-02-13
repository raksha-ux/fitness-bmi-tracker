from bmi_calculator import calculate_bmi
from diet_suggestion import suggest_diet

name = input("Enter your name: ")
height = float(input("Enter height in meters: "))
weight = float(input("Enter weight in kg: "))

bmi = calculate_bmi(height, weight)

print(f"\n{name}, your BMI is:", round(bmi,2))
print(suggest_diet(bmi))