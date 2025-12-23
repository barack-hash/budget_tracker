import src.app.database as database
from src.app.models import Transaction

def display_menu():
    """Displays the main menu to the user."""
    print("\n--- Budget Tracker Menu ---")
    print("1. Add Revenue")
    print("2. Add Expense")
    print("3. View All Transactions")
    print("4. View Balance")
    print("5. Clear All Transactions (RESET IDs)")
    print("6. Exit")
    print("--------------------------")


def get_transaction_details(kind: str):
    while True:
        description = input(f"ENter {kind} description: ").strip()
        if description:
            break
        else:
            print("Description cannot be empty")
    while True:
        try:
            amount = float(input(f"Enter {kind} amount: "))
            if amount > 0:
                break
            else:
                print("amount must be greater than zero")
        except ValueError:
            print("please enter a valid number.")
    return description, amount
def add_revenue():
    print("\n--- Add Revenue ---")
    description, amount = get_transaction_details("revenue")
    tx = Transaction(
        id=None,
        tx_type="revenue",
        description=description,
        amount=amount
    )
    database.add_transaction(tx)
    print("Revenue added successfully.")
def add_expense():
    print("\n--- Add Expense ---")
    description, amount = get_transaction_details("expense")
    tx = Transaction(
        id=None,
        tx_type="expense",
        description=description,
        amount=amount
    )
    database.add_transaction(tx)
    print("Expense added successfully.")

def view_transactions():
    """Displays all transactions."""
    transactions = database.get_all_transaction()
    if not transactions:
        print("No transactions yet.")
        return
    print("\n--- All Transactions ---")
    for tx in transactions:
        print(tx.display())
    print("------------------------")
def view_balance():
    transactions = database.get_all_transaction()

    total_revenue = sum(
        tx.amount for tx in transactions if tx.tx_type == "revenue"
    )
    total_expenses = sum(
        tx.amount for tx in transactions if tx.tx_type == "expense"
    )

    balance = total_revenue - total_expenses

    print("\n--- Current Balance ---")
    print(f"Total Revenue : +{total_revenue:.2f}")
    print(f"Total Expenses: -{total_expenses:.2f}")
    print("------------------------")
    print(f"Balance       : {balance:.2f}")
def clear_transactions():
    """Clears all transactions after a strict confirmation."""
    print("\n!!! WARNING !!!")
    print("This will DELETE all transactions and RESET IDs back to 1.")
    confirm = input("Type YES to confirm: ").strip()

    if confirm == "YES":
        database.clear_all_transactions()
        print("All transactions cleared and IDs reset.")
    else:
        print("Cancelled. Nothing was deleted.")

def run_app():
    while True:
        display_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_revenue()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            view_transactions()
        elif choice == "4":
            view_balance()
        elif choice == "5":
            clear_transactions()
        elif choice == "6":
            print("Goodbye 👋")
            break    
        else:
            print("Invalid choice. Please select 1-6.")
        input("\nPress Enter to continue...")