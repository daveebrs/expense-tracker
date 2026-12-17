
# Expense Tracker
# Author: Justin Dave N. Borres
# Installment 6: Every Job a Function


def print_banner():
    """Print the expense tracker banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print()
    print("MAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Print the program footer."""
    print("-" * 40)
    print(f"Made by: {name} | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message based on expense size."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for expense details and add a record."""
    item = input("Item? ").strip().title()
    amount = float(input("Amount? "))
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print("  " + size_message(amount))


def show_expenses(expenses):
    """Display all saved expenses."""
    if not expenses:
        print("  No expenses yet.")
        return

    for number, expense in enumerate(expenses, start=1):
        print(
            f"  {number}. {expense['item']} "
            f"({expense['category']}): "
            f"${expense['amount']}"
        )


def show_total(expenses, tax_percent, budget):
    """Calculate and display the expense totals."""
    count = len(expenses)
    subtotal = sum(expense["amount"] for expense in expenses)

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")

    if over_budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Run the expense tracker program."""
    expenses = []

    print_banner()

    name = input("What's your name? ").strip().title()
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")
            break

        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer(name)


main()
