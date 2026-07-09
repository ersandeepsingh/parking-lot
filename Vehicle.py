class Vehicle:
    def __init__(self, license_no):
        self.license_no = license_no
        self.ticket = None

    def assign_ticket(self, ticket):
        self.ticket = ticket

    def get_ticket(self):
        return self.ticket