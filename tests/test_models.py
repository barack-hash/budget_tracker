import pytest
from src.app.models import Transaction
def test_create_valid_revenue_transaction():
    tx = Transaction(
        id=None,
        tx_type="revenue",
        description="Salary",
        amount=5000
    )
    assert tx.id is None
    assert tx.tx_type == "revenue"
    assert tx.description == "Salary"
    assert tx.amount == 5000.0
    assert tx.date

def test_create_valid_expense_transaction():
    tx = Transaction(
        id=None,
        tx_type="expense",
        description="Food",
        amount=50
    )
    assert tx.tx_type == "expense"
    assert tx.amount == 50.0
def test_invalid_type_raises_value_error():
    with pytest.raises(ValueError):
        Transaction(id=None, tx_type="gift", description="Test", amount=10)
def test_negative_amount_raises_value_error():
    with pytest.raises(ValueError):
        Transaction(id=None, tx_type="expense", description="Test", amount=-1)
def test_empty_description_raises_value_error():
    with pytest.raises(ValueError):
        Transaction(id=None, tx_type="expense", description="", amount=1)
def test_display_revenue_format():
    tx = Transaction(id=None, tx_type="revenue", description="Consulting", amount=500)
    text = tx.display()
    assert "Consulting" in text
    assert "+500.00" in text
    assert text.startswith("[")
def test_display_expense_format():
    tx = Transaction(id=None, tx_type="expense", description="Coffee", amount=3.5)

    text = tx.display()

    assert "Coffee" in text
    assert "-3.50" in text