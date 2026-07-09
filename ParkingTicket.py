from datetime import datetime
from TicketStatus import TicketStatus

class ParkingTicket:
    ticket_seed = 1000

    def __init__(self, slot_no, vehicle):
        self.ticket_no = ParkingTicket.ticket_seed
        ParkingTicket.ticket_seed += 1
        self.slot_no = slot_no
        self.vehicle = vehicle
        self.entry_time = datetime.now()
        self.exit_time = None
        self.amount = 0.0
        self.status = TicketStatus.ISSUED
        self.payment = None
        vehicle.assign_ticket(self)
        print("Ticket issued: " + str(self.ticket_no))

    def get_ticket_no(self): return self.ticket_no
    def get_slot_no(self): return self.slot_no
    def get_vehicle(self): return self.vehicle
    def get_entry_time(self): return self.entry_time
    def get_exit_time(self): return self.exit_time
    def set_exit_time(self, dt): self.exit_time = dt
    def set_amount(self, amt): self.amount = amt
    def get_amount(self): return self.amount
    def set_status(self, s): self.status = s
    def get_status(self): return self.status
