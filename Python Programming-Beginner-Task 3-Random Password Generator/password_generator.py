import random
import string

while True:
    try:
        length = int(input("Enter password length (minimum 8): "))

        if length < 8:
            print("Password length must be at least 8.")
            continue

        print("\nSelect character types:")
        print("1. Uppercase letters")
        print("2. Lowercase letters")
        print("3. Numbers")
        print("4. Symbols")

        choices = input("Enter your choices (e.g., 1,2,3): ").split(",")

        if len(set(choices)) < 2 or any(choice not in ["1", "2", "3", "4"] for choice in choices):
            print("Please select at least 2 valid character types.")
            continue

        characters = ""

        if "1" in choices:
            characters += string.ascii_uppercase
        if "2" in choices:
            characters += string.ascii_lowercase
        if "3" in choices:
            characters += string.digits
        if "4" in choices:
            characters += string.punctuation

        password = "".join(random.choice(characters) for _ in range(length))

        print("\nGenerated Password:", password)

        again = input("\nGenerate another password? (yes/no): ").lower()

        if again != "yes":
            print("Thank you!")
            break

    except ValueError:
        print("Please enter a valid numeric password length.")