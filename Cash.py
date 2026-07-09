from Payment import Payment
from PaymentStatus import PaymentStatus

class Cash(Payment):
    def initiate_transaction(self):
        self.status = PaymentStatus.COMPLETED
        print(f"Cash payment of ${self.amount} completed.")
        return True