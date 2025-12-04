from datetime import date

from tabulate import tabulate

from db import get_session, init_db
from services import (
    add_expense,
    ensure_default_categories,
    get_monthly_report,
    set_category_budget,
)


def prompt_date(default_today: bool = True) -> date:
    """
    Prompt the user for a date in YYYY-MM-DD format.
    If user presses enter and default_today is True, returns today's date.
    """
    while True:
        user_input = input("Enter date (YYYY-MM-DD) [leave empty for today]: ").strip()
        if not user_input and default_today:
            return date.today()
        try:
            year, month, day = map(int, user_input.split("-"))
            return date(year, month, day)
        except ValueError:
            print("Invalid date format. Please try again.")


def handle_add_expense(session):
    print("\n=== Add Expense ===")
    spending_date = prompt_date()
    amount_str = input("Amount: ").strip()
    try:
        amount = float(amount_str)
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Amount should be a positive number.")
        return

    categories = ensure_default_categories(session)
    print("\nAvailable categories:")
    for idx, cat in enumerate(categories, start=1):
        print(f"{idx}. {cat.name}")
    print(f"{len(categories) + 1}. Other (create new)")

    choice_str = input("Choose category number: ").strip()
    try:
        choice = int(choice_str)
    except ValueError:
        print("Invalid choice.")
        return

    if 1 <= choice <= len(categories):
        category_name = categories[choice - 1].name
    elif choice == len(categories) + 1:
        category_name = input("Enter new category name: ").strip()
        if not category_name:
            print("Category name cannot be empty.")
            return
    else:
        print("Choice out of range.")
        return

    note = input("Optional note/description: ").strip()
    alerts = add_expense(session, amount, spending_date, category_name, note)

    print("\nExpense added successfully.")
    for alert in alerts:
        print(f"ALERT: {alert}")


def handle_set_budget(session):
    print("\n=== Set / Update Monthly Budget ===")
    categories = ensure_default_categories(session)
    print("Categories:")
    for idx, cat in enumerate(categories, start=1):
        print(f"{idx}. {cat.name}")

    choice_str = input("Choose category number: ").strip()
    try:
        choice = int(choice_str)
        category_name = categories[choice - 1].name
    except (ValueError, IndexError):
        print("Invalid choice.")
        return

    today = date.today()
    year_str = input(f"Year [{today.year}]: ").strip()
    month_str = input(f"Month (1-12) [{today.month}]: ").strip()

    try:
        year = int(year_str) if year_str else today.year
        month = int(month_str) if month_str else today.month
        if not (1 <= month <= 12):
            raise ValueError
    except ValueError:
        print("Invalid year or month.")
        return

    amount_str = input("Budget amount for this month: ").strip()
    try:
        amount = float(amount_str)
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Budget amount should be a positive number.")
        return

    budget, created = set_category_budget(session, category_name, year, month, amount)
    action = "created" if created else "updated"
    print(f"Budget {action} for {category_name} - {month}/{year}: {budget.amount}")


def handle_view_report(session):
    print("\n=== Monthly Report ===")
    today = date.today()
    year_str = input(f"Year [{today.year}]: ").strip()
    month_str = input(f"Month (1-12) [{today.month}]: ").strip()

    try:
        year = int(year_str) if year_str else today.year
        month = int(month_str) if month_str else today.month
        if not (1 <= month <= 12):
            raise ValueError
    except ValueError:
        print("Invalid year or month.")
        return

    summary = get_monthly_report(session, year, month)
    if not summary["rows"]:
        print("No expenses found for this month.")
        return

    print(f"\nTotal spending for {month}/{year}: {summary['total_spent']:.2f}")

    table_data = []
    for row in summary["rows"]:
        table_data.append(
            [
                row["category"],
                f"{row['spent']:.2f}",
                f"{row['budget']:.2f}" if row["budget"] is not None else "-",
                f"{row['remaining']:.2f}" if row["remaining"] is not None else "-",
                row["status"],
            ]
        )

    print(
        tabulate(
            table_data,
            headers=["Category", "Spent", "Budget", "Remaining", "Status"],
            tablefmt="grid",
        )
    )

    if summary["alerts"]:
        print("\nAlerts:")
        for alert in summary["alerts"]:
            print(f"- {alert}")


def main() -> None:
    """Entry point for the CLI application."""
    init_db()
    session = get_session()

    print("Welcome to the Expense Tracker!")
    while True:
        print(
            """
Main Menu
---------
1. Add expense
2. Set / update monthly budget
3. View monthly report
4. Exit
"""
        )
        choice = input("Choose an option: ").strip()

        if choice == "1":
            handle_add_expense(session)
        elif choice == "2":
            handle_set_budget(session)
        elif choice == "3":
            handle_view_report(session)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()


