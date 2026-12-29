
expenses = []

def add_expense():
    name = input("Enter expense name: ")
    category = input("Enter category: ")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        expense = {
            "name": name,
            "category": category,
            "amount": amount
        }

        expenses.append(expense)
        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount.")

def view_expenses():
    if not expenses:
        print("No expenses found.")
        return

    print("\n===== EXPENSE DETAILS =====")

    for i, expense in enumerate(expenses, 1):
        print(
            f"{i}. {expense['name']} | "
            f"{expense['category']} | "
            f"Rs.{expense['amount']:.2f}"
        )

def total_expenses():
    total = sum(expense["amount"] for expense in expenses)
    print("Total Expenses: Rs.", round(total, 2))

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice!")
