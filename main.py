# Simple Expense Tracker - Made by Vidya

expenses = []

def add_expense():
    name = input("Expense hesru: ")
    amount = float(input("Amount: "))
    category = input("Category (Food/Travel/Study): ")
    expenses.append({"name": name, "amount": amount, "category": category})
    print("Expense add aaythu!\n")

def view_expenses():
    if not expenses:
        print("Yavude expense illa\n")
        return
    print("\n--- Nanna Expenses ---")
    for e in expenses:
        print(f"{e['name']} - Rs.{e['amount']} - {e['category']}")
    print()

def total_expense():
    total = sum(e["amount"] for e in expenses)
    print(f"Total Expense: Rs.{total}\n")

while True:
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")
    choice = input("Nin choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Sariyada choice haku!\n")
