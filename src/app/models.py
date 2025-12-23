import datetime
class Transaction():
    def __init__(self, id, tx_type, description, amount, date=None):
        if tx_type not in ("revenue", "expense"):
            raise ValueError("Please choose transaction type")
        if not isinstance(amount, (int, float)) or amount < 0:
            raise ValueError("Please correct amount")
        if not description:
            raise ValueError("Please enter description of transaction")
        if date is None:
            self.date = datetime.datetime.today().isoformat()
        else:
            self.date = date
        self.id = id
        self.tx_type = tx_type
        self.description = description
        self.amount = float(amount)
    def display(self):
        symbol = "+" if self.tx_type == "revenue" else "-"
        return f'[{self.date}] {symbol}{self.amount:.2f}: {self.description}'

