
"""
CURRENCY CONVERTER

Converts currencies using fixed exchange rates.
"""

# Sample exchange rates (for learning purposes)
rates = {
    "INR": 1,
    "USD": 0.012,
    "EUR": 0.011
}


def convert_currency(amount, from_currency, to_currency):

    # Convert source currency into INR
    amount_in_inr = amount / rates[from_currency]

    # Convert INR into target currency
    result = amount_in_inr * rates[to_currency]

    return result


while True:

    print("\n===== CURRENCY CONVERTER =====")
    print("Available currencies: INR, USD, EUR")
    print("1. Convert Currency")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        try:
            amount = float(input("Enter amount: "))

            from_currency = input(
                "Convert from (INR/USD/EUR): "
            ).upper()

            to_currency = input(
                "Convert to (INR/USD/EUR): "
            ).upper()

            if from_currency not in rates or to_currency not in rates:
                print("Invalid currency!")
                continue

            if amount < 0:
                print("Amount cannot be negative!")
                continue

            result = convert_currency(
                amount, from_currency, to_currency
            )

            print(
                f"{amount} {from_currency} = "
                f"{result:.2f} {to_currency}"
            )

        except ValueError:
            print("Please enter a valid amount!")

    elif choice == "2":
        print("Thank you for using Currency Converter!")
        break

    else:
        print("Invalid choice! Try again.")
