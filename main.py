
# =====================================================
# EXPENSE TRACKER
# Python Programming Assignment - Semester IV
# Roll Number: RA25315050006
# =====================================================

from datetime import datetime

# Store expense records
expenses = []

# Store monthly budgets
budgets = {}

# Tuple containing default expense categories
categories = (
    "Food",
    "Transport",
    "Education",
    "Shopping",
    "Entertainment",
    "Healthcare",
    "Other"
)


# -----------------------------------------------------
# 1. DISPLAY MENU
# -----------------------------------------------------

def display_menu():
    print("\n" + "=" * 50)
    print("                 EXPENSE TRACKER")
    print("=" * 50)
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. Category-wise Spending")
    print("4. Monthly Expense Summary")
    print("5. View Highest Expense")
    print("6. Set Monthly Budget")
    print("7. Check Budget Status")
    print("8. Delete an Expense")
    print("9. Exit")
    print("=" * 50)


# -----------------------------------------------------
# 2. ADD NEW EXPENSE
# -----------------------------------------------------

def add_expense():
    print("\n========== ADD NEW EXPENSE ==========")

    name = input("Enter expense name: ").strip()
    name = " ".join(name.split()).title()

    if not name:
        print("Expense name cannot be empty!")
        return

    try:
        amount = float(input("Enter amount (Rs.): "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Invalid amount! Enter a valid number.")
        return

    category = input("Enter category: ").strip().title()

    if not category:
        print("Category cannot be empty!")
        return

    date_input = input("Enter date (DD-MM-YYYY): ").strip()

    try:
        date_obj = datetime.strptime(date_input, "%d-%m-%Y")
        expense_date = date_obj.strftime("%d-%m-%Y")

    except ValueError:
        print("Invalid date! Use DD-MM-YYYY.")
        return

    expense = {
        "name": name,
        "amount": amount,
        "category": category,
        "date": expense_date
    }

    expenses.append(expense)

    print("\nExpense added successfully!")
    print(f"Name     : {name}")
    print(f"Amount   : Rs. {amount:.2f}")
    print(f"Category : {category}")
    print(f"Date     : {expense_date}")


# -----------------------------------------------------
# 3. VIEW ALL EXPENSES
# -----------------------------------------------------

def view_expenses():
    print("\n========== ALL EXPENSES ==========")

    if not expenses:
        print("No expenses recorded yet.")
        return

    print("-" * 75)
    print(f"{'No.':<5}{'Name':<20}{'Category':<18}{'Date':<15}{'Amount':>12}")
    print("-" * 75)

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index:<5}"
            f"{expense['name']:<20}"
            f"{expense['category']:<18}"
            f"{expense['date']:<15}"
            f"Rs. {expense['amount']:>7.2f}"
        )

    print("-" * 75)


# -----------------------------------------------------
# 4. CATEGORY-WISE SPENDING
# -----------------------------------------------------

def category_spending():
    print("\n========== CATEGORY-WISE SPENDING ==========")

    if not expenses:
        print("No expenses available.")
        return

    category_totals = {}

    # Set stores unique categories
    unique_categories = set()

    for expense in expenses:
        category = expense["category"]
        unique_categories.add(category)

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] += expense["amount"]

    for category in sorted(unique_categories):
        print(f"{category:<20}: Rs. {category_totals[category]:.2f}")

    print("-" * 40)
    print(f"Total Categories: {len(unique_categories)}")


# -----------------------------------------------------
# 5. MONTHLY EXPENSE SUMMARY
# -----------------------------------------------------

def monthly_summary():
    print("\n========== MONTHLY SUMMARY ==========")

    month = input("Enter month and year (MM-YYYY): ").strip()

    try:
        datetime.strptime(month, "%m-%Y")

    except ValueError:
        print("Invalid month! Use MM-YYYY.")
        return

    monthly_expenses = []

    for expense in expenses:
        if expense["date"][3:] == month:
            monthly_expenses.append(expense)

    if not monthly_expenses:
        print("No expenses found for this month.")
        return

    total = sum(expense["amount"] for expense in monthly_expenses)
    average = total / len(monthly_expenses)

    print(f"\nMonth: {month}")
    print(f"Number of expenses: {len(monthly_expenses)}")
    print(f"Total spending: Rs. {total:.2f}")
    print(f"Average expense: Rs. {average:.2f}")


# -----------------------------------------------------
# 6. HIGHEST EXPENSE
# -----------------------------------------------------

def highest_expense():
    print("\n========== HIGHEST EXPENSE ==========")

    if not expenses:
        print("No expenses available.")
        return

    highest = max(expenses, key=lambda expense: expense["amount"])

    print(f"Expense Name : {highest['name']}")
    print(f"Category     : {highest['category']}")
    print(f"Amount       : Rs. {highest['amount']:.2f}")
    print(f"Date         : {highest['date']}")


# -----------------------------------------------------
# 7. SET MONTHLY BUDGET
# -----------------------------------------------------

def set_budget():
    print("\n========== SET MONTHLY BUDGET ==========")

    month = input("Enter month (MM-YYYY): ").strip()

    try:
        datetime.strptime(month, "%m-%Y")

    except ValueError:
        print("Invalid month! Use MM-YYYY.")
        return

    try:
        amount = float(input("Enter monthly budget (Rs.): "))

        if amount <= 0:
            print("Budget must be greater than zero!")
            return

    except ValueError:
        print("Invalid budget amount!")
        return

    budgets[month] = amount

    print(f"Budget for {month} set to Rs. {amount:.2f}")


# -----------------------------------------------------
# 8. CHECK BUDGET STATUS
# -----------------------------------------------------

def budget_status():
    print("\n========== BUDGET STATUS ==========")

    month = input("Enter month (MM-YYYY): ").strip()

    try:
        datetime.strptime(month, "%m-%Y")

    except ValueError:
        print("Invalid month! Use MM-YYYY.")
        return

    if month not in budgets:
        print("No budget has been set for this month.")
        return

    total = 0

    for expense in expenses:
        if expense["date"][3:] == month:
            total += expense["amount"]

    budget = budgets[month]
    remaining = budget - total

    print(f"\nMonthly Budget : Rs. {budget:.2f}")
    print(f"Total Spending : Rs. {total:.2f}")

    if total > budget:
        print(f"Budget Exceeded: Rs. {abs(remaining):.2f}")

    elif total == budget:
        print("You have reached your monthly budget!")

    elif total >= budget * 0.80:
        print(f"Warning! Only Rs. {remaining:.2f} remaining.")

    else:
        print(f"Remaining Budget: Rs. {remaining:.2f}")


# -----------------------------------------------------
# 9. SPENDING PATTERN ANALYZER
# -----------------------------------------------------

def spending_analyzer():
    print("\n========== SPENDING PATTERN ANALYZER ==========")

    if not expenses:
        print("No expenses available.")
        return

    month = input("Enter month (MM-YYYY): ").strip()

    try:
        datetime.strptime(month, "%m-%Y")

    except ValueError:
        print("Invalid month! Use MM-YYYY.")
        return

    category_totals = {}

    for expense in expenses:

        if expense["date"][3:] == month:
            category = expense["category"]

            category_totals[category] = (
                category_totals.get(category, 0) + expense["amount"]
            )

    if not category_totals:
        print("No expenses found for this month.")
        return

    total = sum(category_totals.values())

    highest_category = max(category_totals, key=category_totals.get)

    print(f"\nSpending Analysis for {month}")
    print("-" * 45)

    for category, amount in category_totals.items():
        percentage = (amount / total) * 100

        print(f"{category:<18}: Rs. {amount:.2f} ({percentage:.1f}%)")

    print("-" * 45)
    print(f"Highest Spending Category: {highest_category}")


# -----------------------------------------------------
# 10. DELETE EXPENSE
# -----------------------------------------------------

def delete_expense():
    print("\n========== DELETE EXPENSE ==========")

    if not expenses:
        print("No expenses available to delete.")
        return

    view_expenses()

    try:
        number = int(input("\nEnter expense number to delete: "))

        if number < 1 or number > len(expenses):
            print("Invalid expense number!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    deleted = expenses.pop(number - 1)

    print(f"\nExpense '{deleted['name']}' deleted successfully!")


# -----------------------------------------------------
# 11. MAIN PROGRAM
# -----------------------------------------------------

def main():

    while True:

        display_menu()

        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            category_spending()

        elif choice == "4":
            monthly_summary()

        elif choice == "5":
            highest_expense()

        elif choice == "6":
            set_budget()

        elif choice == "7":
            budget_status()

        elif choice == "8":
            delete_expense()

        elif choice == "9":
            print("\nThank you for using Expense Tracker!")
            print("Have a great day!")
            break

        else:
            print("\nInvalid choice! Please select between 1 and 9.")


# Start the application
if __name__ == "__main__":
    main()
