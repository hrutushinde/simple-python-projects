
def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b==0:
        return "Error: cant divide by zero"
    return a/b


while True:
    print("\n____SIMPLE CALCULATOR____")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice(1-5): ")

    if choice == "5":
        print("Thank You for using Hrutu's Calculator")
        break

    if choice not in ["1","2","3","4"]:
        print("Invalid choice, choose between 1-5")
        continue

    try:
        num1 = float(input("Enter 1st Number: "))
        num2 = float(input("Enter 2nd Number: "))

        if choice == "1":
            result = add(num1,num2)

        elif choice == "2":
            result = subtract(num1,num2)

        elif choice == "3":
            result = multiply(num1,num2)

        elif choice == "4":
            result = divide(num1,num2)

        print("Result:", result)

    except ValueError:
        print("Invalid Input, enter numeric values only")
