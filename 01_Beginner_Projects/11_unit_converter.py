
"""
UNIT CONVERTER

Converts different units of measurement.
"""

def km_to_miles(value):
    return value * 0.621371

def miles_to_km(value):
    return value / 0.621371

def celsius_to_fahrenheit(value):
    return (value * 9/5) + 32

def fahrenheit_to_celsius(value):
    return (value - 32) * 5/9

def kg_to_pounds(value):
    return value * 2.20462

def pounds_to_kg(value):
    return value / 2.20462

def meters_to_feet(value):
    return value * 3.28084

def feet_to_meters(value):
    return value / 3.28084


while True:
    print("\n===== UNIT CONVERTER =====")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Kilograms to Pounds")
    print("6. Pounds to Kilograms")
    print("7. Meters to Feet")
    print("8. Feet to Meters")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "9":
        print("Thank you for using Unit Converter!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6", "7", "8"]:
        print("Invalid choice! Try again.")
        continue

    try:
        value = float(input("Enter the value: "))

        if choice == "1":
            result = km_to_miles(value)
        elif choice == "2":
            result = miles_to_km(value)
        elif choice == "3":
            result = celsius_to_fahrenheit(value)
        elif choice == "4":
            result = fahrenheit_to_celsius(value)
        elif choice == "5":
            result = kg_to_pounds(value)
        elif choice == "6":
            result = pounds_to_kg(value)
        elif choice == "7":
            result = meters_to_feet(value)
        else:
            result = feet_to_meters(value)

        print("Converted value:", round(result, 2))

    except ValueError:
        print("Please enter a valid number!")
