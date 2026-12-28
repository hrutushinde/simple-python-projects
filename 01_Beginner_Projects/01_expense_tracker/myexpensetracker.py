import csv 
from collections import defaultdict
from pathlib import Path
from datetime import datetime

FILE = Path("expenses.csv")
HEADERS = ["date" , "amount" , "category" , "note"]

def add_expenses(amount , category, note, date): #append expenses
    if amount <=0:
        raise ValueError("Amount has to be positive")

    new_file = not FILE.exists()

    with FILE.open("a" , newline = "" , encoding = "utf-8")as f:
        writer = csv.writer(f)

        if new_file:
            writer.writerow(HEADERS)

        writer.writerow([date , amount , category.lower(),note])
    print("Expenses added successfully !")

def list_expenses():#list of all expenses
    if not FILE.exists():
        print("No expenses Found")
        return
    with FILE.open(encoding = "utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            print(row["date"], row["amount"] , row["category"], row["note"])

def category_totals(): #total
    result = defaultdict(float)

    if not FILE.exists():
        print("no expenses found")
        return

    with FILE.open(encoding = "utf-8") as f:
        for row in csv.DictReader(f):
            result[row["category"]] += float(row["amount"])
    print("\nCategory totals : ")

    for category , total in result.items():
        print(f"{category}: {total:.2f}")

def monthly_expenses(month):
    if not FILE.exists():
        print("No expenses found")
        return

    total = 0

    with FILE.open(encoding= "utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if row["date"].startswith(month):
                print(row)
            total+=float(row["amount"])
    print(f"\nMonthly Total:: Rs.{total:.2f}")

#menu
while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. List Expenses")
    print("3. Category Totals")
    print("4. Monthly totals")
    print("5. Exit")

    choice = input("Enter choice: ")

    try:
        if choice =="1":
            amount = float(input("Enter Amount: "))
            category = input("Enter Category: ").strip()

            if not category:
                raise ValueError("Category cant be empty")

            note = input("Enter the note: ")

            date = input("Enter Date : ")
            datetime.strptime(date , "%d-%m-%Y")
            add_expenses(amount,category,note,date)

        elif choice == "2":
            list_expenses()

        elif choice == "3":
            category_totals()

        elif choice == "4":
            month = input("Enter month(MM-YYYY)")
            datetime.strptime(month , "%m-%Y")
            monthly_expenses(month)

        elif choice == "5":
            print("Thanks for using Tracker")
            break

        else:
            print("Invalid choice")

    except ValueError as e:
        print("Invalid Input:" , e)

    except OSError as e:
        print("file error: ",e)


