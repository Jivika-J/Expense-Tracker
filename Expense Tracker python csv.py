import csv
from datetime import datetime

FILE_NAME = "expenses.csv"


def add_expense(amount, category, note):
    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category, note])

    print("Expense added successfully.")


def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            expenses = list(reader)

            if not expenses:
                print("No expenses found.")
                return

            print("\nDate       | Amount | Category | Note")
            print("--------------------------------------")
            for row in expenses:
                print(f"{row[0]} | ₹{row[1]} | {row[2]} | {row[3]}")

    except FileNotFoundError:
        print("No expenses recorded yet.")


def total_expenses():
    total = 0
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                total += float(row[1])

        print(f"\nTotal Expenses: ₹{total:.2f}")

    except FileNotFoundError:
        print("No expenses recorded yet.")


def category_summary():
    categories = {}

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                category = row[2]
                amount = float(row[1])
                categories[category] = categories.get(category, 0) + amount

        print("\nCategory-wise Spending:")
        for category, amount in categories.items():
            print(f"{category}: ₹{amount:.2f}")

    except FileNotFoundError:
        print("No expenses recorded yet.")


# -------- Main Program --------
while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Category Summary")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "1":
        try:
            amount = float(input("Enter amount: ₹"))
            if amount <= 0:
                print("Amount must be positive.")
                continue

            category = input("Enter category: ")
            note = input("Enter note (optional): ")

            add_expense(amount, category, note)

        except ValueError:
            print("Invalid amount.")

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        category_summary()

    elif choice == "5":
        print("Exiting Expense Tracker.")
        break

    else:
        print("Invalid option. Try again.")

