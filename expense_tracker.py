
import json

expenses = []

# Add Expense
def add_expense():
    name = input("Enter expense name: ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    expenses.append({
        "name": name,
        "category": category,
        "amount": amount
    })

    print("Expense added successfully!")


# View Expenses
def view_expenses():
    if len(expenses) == 0:
        print("No expenses recorded!")
    else:
        print("\n--- ALL EXPENSES ---")
        for e in expenses:
            print("Name:", e["name"])
            print("Category:", e["category"])
            print("Amount: Rs.", e["amount"])
            print("-------------------")


# Calculate Total Expenses
def total_expenses():
    total = 0
    for e in expenses:
        total += e["amount"]

    print("Total Expenses: Rs.", total)


# Find Highest Expense
def highest_expense():
    if len(expenses) == 0:
        print("No expenses recorded!")
    else:
        high = max(expenses, key=lambda e: e["amount"])
        print("Highest Expense:", high["name"])
        print("Amount: Rs.", high["amount"])


# Category Summary
def category_summary():
    summary = {}

    for e in expenses:
        category = e["category"]
        summary[category] = summary.get(category, 0) + e["amount"]

    print("\n--- CATEGORY SUMMARY ---")
    for category, amount in summary.items():
        print(category, ": Rs.", amount)


# Save Expenses
def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)

    print("Expenses saved successfully!")


# Load Expenses
def load_expenses():
    global expenses

    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        expenses = []


# Main Menu
load_expenses()

while True:
    print("\n===== SMART EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Highest Expense")
    print("5. Category Summary")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        highest_expense()

    elif choice == "5":
        category_summary()

    elif choice == "6":
        save_expenses()
        print("Thank you for using Smart Expense Tracker!")
        break

    else:
        print("Invalid choice! Try again.")
