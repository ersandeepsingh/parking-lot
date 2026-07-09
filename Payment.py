from datetime import datetime
from PaymentStatus import PaymentStatus

class Payment:
    def __init__(self, amount):
        self.amount = amount
        self.status = PaymentStatus.PENDING
        self.timestamp = datetime.now()

    def initiate_transaction(self):
        raise NotImplementedError