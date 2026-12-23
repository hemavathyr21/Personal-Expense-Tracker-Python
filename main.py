import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"


def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])


create_file()

print("=" * 40)
print("     PERSONAL EXPENSE TRACKER")
print("=" * 40)
print("CSV storage initialized successfully!")
def add_expense():
    print("\n--- ADD NEW EXPENSE ---")

    expense_date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if expense_date == "":
        expense_date = str(date.today())

    category = input("Enter category (Food/Travel/Shopping/Bills): ")

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero!")
            return
    except ValueError:
        print("Please enter a valid amount!")
        return

    description = input("Enter description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([expense_date, category, amount, description])

    print("\nExpense added successfully!")
    def view_expenses():
        print("\n--- ALL EXPENSES ---")

        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader)
            found = False

            for row in reader:
                print(
                    f"Date: {row[0]} | "
                    f"Category: {row[1]} | "
                    f"Amount: ₹{row[2]} | "
                    f"Description: {row[3]}"
                )
                found = True

            if not found:
                print("No expenses recorded yet!")
    def filter_expenses():
        search_category = input("\nEnter category to filter: ").strip().lower()

    print(f"\n--- {search_category.upper()} EXPENSES ---")

    found = False

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[1].strip().lower() == search_category:
                print(row)
                found = True

    if not found:
        print("No expenses found in this category!")
    def category_summary():
        print("\n--- CATEGORY SUMMARY ---")

    summary = {}

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            category = row[1].strip().title()
            amount = float(row[2])

            summary[category] = summary.get(category, 0) + amount

    if not summary:
        print("No expenses available!")
        return

    for category, total in summary.items():
        print(f"{category}: ₹{total:.2f}")

    print("-------------------------")
    print(f"Total Expenses: ₹{sum(summary.values()):.2f}")
    def main():
        while True:
            print("\n===== PERSONAL EXPENSE TRACKER =====")
            print("1. Add Expense")
            print("2. View All Expenses")
            print("3. Filter Expenses by Category")
            print("4. Category-wise Summary")
            print("5. Exit")

            choice = input("\nEnter your choice (1-5): ")

            if choice == "1":
                add_expense()

            elif choice == "2":
                view_expenses()

            elif choice == "3":
                filter_expenses()

            elif choice == "4":
                category_summary()

            elif choice == "5":
                print("Thank you for using Personal Expense Tracker!")
                break

            else:
                print("Invalid choice! Please try again.")


    if __name__ == "__main__":
        main()