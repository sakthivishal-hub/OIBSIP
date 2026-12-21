weight = input("Enter your weight in kg: ")
height = input("Enter your height in metres: ")

try:
    weight = float(weight)
    height = float(height)

    if weight <= 0 or height <= 0:
        print("Error: Weight and height must be positive values.")

    else:
        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        print("\nYour BMI:", round(bmi, 2))
        print("Category:", category)

except ValueError:
    print("Error: Please enter valid numeric values.")