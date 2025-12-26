def get_positive_float(message):
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            else:
                print("Please enter a positive number")
        except ValueError:
            print("Please enter a valid number")

def calculate_bmi(weight, height):
    bmi = weight / (height * height)
    return bmi

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "overweight"
    else:
        return "obese"

print("Welcome to the BMI Calculator")

weight = get_positive_float("Please weight in kg:")
height = get_positive_float("Please enter height in meter: ")

bmi=calculate_bmi(weight, height)
category = bmi_category(bmi)

print("Your BMI is", bmi)
print("Your category is", category)

