"""
Expense Tracker Application
----------------------------
A menu-driven console application that stores expense records in a CSV file.

Each expense record has:
    - Date    (YYYY-MM-DD)
    - Category
    - Amount
    - Note (optional)

Features:
    1. Add a new expense
    2. View all expenses with total amount spent
    3. View category-wise spending summary
    4. Exit

Author: Claude
"""

import csv
import os
from datetime import datetime

CSV_FILE = "expenses.csv"
FIELDNAMES = ["Date", "Category", "Amount", "Note"]


# ---------------------------------------------------------------------------
# File handling helpers
# ---------------------------------------------------------------------------

def initialize_file():
    """Create the CSV file with a header row if it doesn't already exist."""
    if not os.path.exists(CSV_FILE):
        try:
            with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
                writer.writeheader()
        except OSError as e:
            print(f"Error: Could not create the data file. ({e})")


def read_expenses():
    """Read and return all expenses from the CSV file as a list of dicts."""
    expenses = []
    try:
        with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Skip malformed / incomplete rows gracefully
                try:
                    row["Amount"] = float(row["Amount"])
                    expenses.append(row)
                except (ValueError, TypeError, KeyError):
                    continue
    except FileNotFoundError:
        # No expenses recorded yet; return an empty list
        pass
    except OSError as e:
        print(f"Error: Could not read the data file. ({e})")
    return expenses


def append_expense(expense):
    """Append a single expense record (dict) to the CSV file."""
    try:
        with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writerow(expense)
        return True
    except OSError as e:
        print(f"Error: Could not save the expense. ({e})")
        return False


# ---------------------------------------------------------------------------
# Input validation helpers
# ---------------------------------------------------------------------------

def get_valid_date():
    """Prompt the user for a date, validating the YYYY-MM-DD format.
    Pressing Enter with no input defaults to today's date."""
    while True:
        date_str = input("Enter date (YYYY-MM-DD) [Enter for today]: ").strip()
        if date_str == "":
            return datetime.now().strftime("%Y-%m-%d")
        try:
            valid_date = datetime.strptime(date_str, "%Y-%m-%d")
            return valid_date.strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD (e.g. 2026-08-07).")


def get_valid_category():
    """Prompt the user for a non-empty category name."""
    while True:
        category = input("Enter category (e.g. Food, Travel, Bills): ").strip()
        if category:
            return category.title()
        print("Category cannot be empty. Please try again.")


def get_valid_amount():
    """Prompt the user for a positive numeric amount."""
    while True:
        amount_str = input("Enter amount spent: ").strip()
        try:
            amount = float(amount_str)
            if amount <= 0:
                print("Amount must be a positive number. Please try again.")
                continue
            return round(amount, 2)
        except ValueError:
            print("Invalid amount. Please enter a numeric value (e.g. 250.50).")


def get_optional_note():
    """Prompt the user for an optional note."""
    note = input("Enter a note (optional, press Enter to skip): ").strip()
    return note


# ---------------------------------------------------------------------------
# Core features
# ---------------------------------------------------------------------------

def add_expense():
    """Collect expense details from the user and save them to the CSV file."""
    print("\n--- Add New Expense ---")
    date = get_valid_date()
    category = get_valid_category()
    amount = get_valid_amount()
    note = get_optional_note()

    expense = {
        "Date": date,
        "Category": category,
        "Amount": amount,
        "Note": note,
    }

    if append_expense(expense):
        print("Expense added successfully!\n")


def view_all_expenses():
    """Display all recorded expenses in a formatted table along with the total."""
    print("\n--- All Expenses ---")
    expenses = read_expenses()

    if not expenses:
        print("No expenses recorded yet.\n")
        return

    header = f"{'Date':<12}{'Category':<15}{'Amount':>10}   Note"
    print(header)
    print("-" * len(header))

    total = 0.0
    for exp in expenses:
        amount = exp["Amount"]
        total += amount
        note = exp.get("Note", "")
        print(f"{exp['Date']:<12}{exp['Category']:<15}{amount:>10.2f}   {note}")

    print("-" * len(header))
    print(f"Total amount spent: {total:.2f}\n")


def view_category_summary():
    """Display a category-wise breakdown of total spending."""
    print("\n--- Category-wise Spending Summary ---")
    expenses = read_expenses()

    if not expenses:
        print("No expenses recorded yet.\n")
        return

    summary = {}
    for exp in expenses:
        category = exp["Category"]
        amount = exp["Amount"]
        summary[category] = summary.get(category, 0.0) + amount

    grand_total = sum(summary.values())

    header = f"{'Category':<15}{'Amount':>10}{'% of Total':>14}"
    print(header)
    print("-" * len(header))

    for category, amount in sorted(summary.items(), key=lambda x: x[1], reverse=True):
        percentage = (amount / grand_total * 100) if grand_total else 0
        print(f"{category:<15}{amount:>10.2f}{percentage:>13.1f}%")

    print("-" * len(header))
    print(f"Grand total: {grand_total:.2f}\n")


# ---------------------------------------------------------------------------
# Menu / main program loop
# ---------------------------------------------------------------------------

def display_menu():
    print("=" * 40)
    print("           EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add a new expense")
    print("2. View all expenses")
    print("3. View category-wise summary")
    print("4. Exit")
    print("=" * 40)


def get_menu_choice():
    """Prompt for a menu choice and validate it's an integer within range."""
    choice = input("Enter your choice (1-4): ").strip()
    try:
        choice_num = int(choice)
        if choice_num not in (1, 2, 3, 4):
            raise ValueError
        return choice_num
    except ValueError:
        print("Invalid choice. Please enter a number between 1 and 4.\n")
        return None


def main():
    initialize_file()
    print("Welcome to the Expense Tracker!\n")

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice is None:
            continue
        elif choice == 1:
            add_expense()
        elif choice == 2:
            view_all_expenses()
        elif choice == 3:
            view_category_summary()
        elif choice == 4:
            print("Thank you for using Expense Tracker. Goodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Exiting gracefully. Goodbye!")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
