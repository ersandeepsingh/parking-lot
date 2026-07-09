from datetime import datetime
from ParkingLot import ParkingLot
from TicketStatus import TicketStatus
from Cash import Cash
from CreditCard import CreditCard

class Exit:
    def __init__(self, id_):
        self.id = id_

    def validate_ticket(self, t):
        now = datetime.now()
        t.set_exit_time(now)
        hrs = (now - t.get_entry_time()).total_seconds() / 3600.0
        fee = ParkingLot.get_instance().rate.calculate(hrs, t.get_vehicle(), ParkingLot.get_instance().get_spot(t.get_slot_no()))
        t.set_amount(fee)
        print(f"Ticket {t.get_ticket_no()} | Parked: {hrs:.2f} hrs | Fee: ${fee:.2f}")
        p = CreditCard(fee) if fee > 10 else Cash(fee)
        p.initiate_transaction()
        ParkingLot.get_instance().free_slot(t.get_slot_no())
        t.set_status(TicketStatus.PAID)