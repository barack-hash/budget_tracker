from src.app.models import Transaction
import src.app.database as database
def test_add_and_get_transaction():
    database.init_db()

    tx = Transaction(
        id=None,
        tx_type="revenue",
        description="Test Income",
        amount=100
    )

    database.add_transaction(tx)

    transactions = database.get_all_transaction()

    assert len(transactions) >= 1
    newest = transactions[0]
    assert newest.tx_type == "revenue"
    assert newest.description == "Test Income"
    assert newest.amount == 100.0