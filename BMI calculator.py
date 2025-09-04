def bmi_category_male(bmi):
    if bmi < 20:
        return "Underweight"
    elif 20 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    elif 30 <= bmi < 35:
        return "Obesity class 1"
    elif 35 <= bmi < 40:
        return "Obesity class 2"
    else:
        return "Obesity class 3"


def bmi_category_female(bmi):
    if bmi < 18:
        return "Underweight"
    elif 18 <= bmi < 24:
        return "Normal weight"
    elif 25 <= bmi < 29:
        return "Overweight"
    elif 30 <= bmi < 34:
        return "Obesity class 1"
    elif 35 <= bmi < 39:
        return "Obesity class 2"
    else:
        return "Obesity class 3"


def waist_to_height_ratio(waist_ratio):
    if 0.4 <= waist_ratio < 0.49:
        return "Healthy"
    elif 0.5 <= waist_ratio < 0.59:
        return "At risk"
    elif 0.6 <= waist_ratio < 0.69:
        return "Moderate risk"
    elif 0.7 <= waist_ratio < 0.79:
        return "High risk"
    else:
        return "Very high risk"


# Input information
weight = input("What is your weight (kg)?")
height = input("What is your height (m)?")
gender = input("What is your gender (Male/Female)?")
waist = input("What is your waist circumference (cm)?")

# Convert height to cm for waist ratio calculation
height_cm = float(height) * 100

# Print welcome message
print("Welcome to the BMI and Waist-to-Height Ratio Calculator!")
print("Calculating your BMI and waist-to-height ratio...")

# BMI calculation
bmi = float(weight) / (float(height) ** 2)

# Waist-to-height ratio calculation
waist_ratio = float(waist) / height_cm

# Determine BMI category
if gender == "Male":
    category = bmi_category_male(bmi)
    waist_category = waist_to_height_ratio(waist_ratio)
elif gender == "Female":
    category = bmi_category_female(bmi)
    waist_category = waist_to_height_ratio(waist_ratio)
else:
    category = "Unknown gender"

# Print results and thank the user
print(f"Your BMI is {bmi}")
print(f"Your body type is {category}")
print(f"Your waist to height ratio is {waist_ratio}")
print(f"Your risk category is {waist_category}")
print("Thank you for using the BMI calculator!")
