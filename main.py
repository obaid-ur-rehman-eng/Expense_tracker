# Expense Tracker (command line)

import csv
import os
from datetime import date

DATA_FILE = "expenses.csv"
FIELDS = ["date", "category", "amount", "note"]


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, newline="") as file:
        reader = csv.DictReader(file)
        expenses = []
        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)
        return expenses


def save_expenses(expenses):
    with open(DATA_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses):
    category = input("Category (food, transport, etc.): ").strip().lower()
    if category == "":
        print("Category cannot be empty")
        return
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Please enter a number")
        return
    if amount <= 0:
        print("Amount must be more than 0")
        return
    note = input("Note (optional): ").strip()

    expenses.append({
        "date": str(date.today()),
        "category": category,
        "amount": amount,
        "note": note,
    })
    save_expenses(expenses)
    print("Expense added")


def view_expenses(expenses):
    if not expenses:
        print("No expenses yet")
        return
    print("\nNo. | Date       | Category   | Amount  | Note")
    for i, e in enumerate(expenses, start=1):
        print(f"{i:<3} | {e['date']} | {e['category']:<10} | {e['amount']:<7.0f} | {e['note']}")


def show_total(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"\nTotal spent: Rs {total:.0f}")


def show_by_category(expenses):
    if not expenses:
        print("No expenses yet")
        return
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    print("\nSpending by category:")
    for category, amount in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        print(f"  {category}: Rs {amount:.0f}")


def delete_expense(expenses):
    view_expenses(expenses)
    if not expenses:
        return
    try:
        number = int(input("Number to delete: "))
    except ValueError:
        print("Please enter a number")
        return
    if 1 <= number <= len(expenses):
        removed = expenses.pop(number - 1)
        save_expenses(expenses)
        print(f"Deleted: {removed['category']} Rs {removed['amount']:.0f}")
    else:
        print("Invalid number")


def main():
    expenses = load_expenses()
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Show total")
        print("4. Show by category")
        print("5. Delete an expense")
        print("6. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            show_by_category(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("Goodbye")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()