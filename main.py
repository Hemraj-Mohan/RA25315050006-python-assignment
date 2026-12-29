# ============================================
# EXPENSE TRACKER
# Python Programming Assignment - Semester IV
# Roll Number: RA25315050006
# ============================================

# List to store all expense records
expenses = []


# Function to display the main menu
def display_menu():
    print("\n" + "=" * 45)
    print("              EXPENSE TRACKER")
    print("=" * 45)
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. Category-wise Spending")
    print("4. Monthly Expense Summary")
    print("5. View Highest Expense")
    print("6. Set Monthly Budget")
    print("7. Check Budget Status")
    print("8. Delete an Expense")
    print("9. Exit")
    print("=" * 45)


# Main program loop
while True:
    display_menu()

    choice = input("Enter your choice (1-9): ").strip()

    if choice == "1":
        print("\nAdd New Expense selected.")

    elif choice == "2":
        print("\nView All Expenses selected.")

    elif choice == "3":
        print("\nCategory-wise Spending selected.")

    elif choice == "4":
        print("\nMonthly Expense Summary selected.")

    elif choice == "5":
        print("\nHighest Expense selected.")

    elif choice == "6":
        print("\nSet Monthly Budget selected.")

    elif choice == "7":
        print("\nCheck Budget Status selected.")

    elif choice == "8":
        print("\nDelete an Expense selected.")

    elif choice == "9":
        print("\nThank you for using Expense Tracker!")
        break

    else:
        print("\nInvalid choice! Please enter a number from 1 to 9.")


