from AccountStatus import AccountStatus
from Person import Person

class Account:
    def __init__(self, user_name: str, password: str, person: 'Person', status: AccountStatus = AccountStatus.ACTIVE):
        self.user_name = user_name
        self.password = password
        self.person = person
        self.status = status

    def reset_password(self):
        # Simple simulation: resets to "password123"
        self.password = "password123"
        print(f"Password for {self.user_name} reset to default.")
        return True
