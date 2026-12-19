from models import Expense
from storage import load_expenses, save_expenses

def main():
    expenses = load_expenses()

    while True:
        print("\n1. Add Expense")
        print("2. Show Expenses & Total")
        print("3. Save & Exit")

        choice = input("Choose: ")

        if choice == "1":
            title = input("Enter expense title: ")

            try:
                amount = float(input("Enter amount: "))
                expense = Expense(title, amount)
                expenses.append(expense)
                print("Expense added successfully!")

            except ValueError as e:
                print("Error:", e)

        elif choice == "2":
            total = 0

            if len(expenses) == 0:
                print("No expenses found.")

            else:
                for expense in expenses:
                    print(expense)
                    total += expense.amount

                print("Total:", total, "EGP")

        elif choice == "3":
            save_expenses(expenses)
            print("Expenses saved. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()