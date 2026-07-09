from Payment import Payment
from PaymentStatus import PaymentStatus

class CreditCard(Payment):
    def initiate_transaction(self):
        self.status = PaymentStatus.COMPLETED
        print(f"Credit card payment of ${self.amount} completed.")
        return True