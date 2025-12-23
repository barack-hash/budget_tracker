import sqlite3
from src.app.models import Transaction
DB_file = "budget.db"
def get_db_connection():
    with sqlite3.connect(DB_file) as conn:
        conn.row_factory = sqlite3.Row
        return conn
def init_db():
    with sqlite3.connect(DB_file) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    type TEXT NOT NULL,
                    description TEXT NOT NULL,
                    date TEXT NOT NULL,
                    amount REAL NOT NULL
                         )
            """)
        conn.commit()
        print("Database initialized")
def add_transaction(transaction: Transaction):
    with sqlite3.connect(DB_file) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO transactions (type, description, amount, date) VALUES(?,?,?,?)""", 
                       (transaction.tx_type,
                        transaction.description,
                        transaction.amount,
                        transaction.date
                        )           
                    )
        conn.commit()
def get_all_transaction():
    with sqlite3.connect(DB_file) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM transactions ORDER BY date DESC")
        rows = cursor.fetchall()
        
        transactions = []
        for row in rows:
            tx = Transaction(
                id=row["id"],
                tx_type=row["type"],
                description=row["description"],
                amount=row["amount"],
                date=row["date"]
            )
            transactions.append(tx)
        return transactions
def clear_all_transactions():
    with sqlite3.connect(DB_file) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM transactions;")
        cursor.execute("DELETE FROM sqlite_sequence WHERE name='transactions';")
        conn.commit()




        


  