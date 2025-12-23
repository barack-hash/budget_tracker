from src.app import database
from src.app.models import Transaction

def test_clear_resets_id_to_1():
    # fresh start
    database.init_db()
    database.clear_all_transactions()

    # add one transaction
    tx = Transaction(id=None, tx_type="revenue", description="First after reset", amount=10)
    database.add_transaction(tx)

    # fetch and verify
    transactions = database.get_all_transaction()
    assert len(transactions) >= 1
    newest = transactions[0]
    assert newest.id == 1