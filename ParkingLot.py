from ParkingTicket import ParkingTicket
from ParkingRate import ParkingRate
from Car import Car
from Van import Van
from Truck import Truck
from Motorcycle import Motorcycle
from Compact import Compact
from Large import Large
from Accessible import Accessible
from MotorcycleSpot import MotorcycleSpot

class ParkingLot:
    _instance = None

    def __init__(self):
        self.rate = ParkingRate()
        self.spots = {}
        self.tickets = {}
        self.boards = []

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = ParkingLot()
        return cls._instance

    def add_spot(self, s): self.spots[s.get_id()] = s
    def add_display_board(self, b): self.boards.append(b)
    def get_spot(self, id_): return self.spots.get(id_)
    def free_slot(self, id_):
        s = self.get_spot(id_)
        if s: s.remove_vehicle()
    def get_all_spots(self): return self.spots.values()

    def park_vehicle(self, v):
        for s in self.spots.values():
            if s.is_free and self.can_fit(v, s):
                s.assign_vehicle(v)
                t = ParkingTicket(s.get_id(), v)
                self.tickets[t.get_ticket_no()] = t
                return t
        print("Sorry, parking lot is full. New cars cannot be parked.")
        return None

    def can_fit(self, v, s):
        if isinstance(v, Motorcycle) and isinstance(s, MotorcycleSpot): return True
        if (isinstance(v, Truck) or isinstance(v, Van)) and isinstance(s, Large): return True
        if isinstance(v, Car) and (isinstance(s, Compact) or isinstance(s, Accessible)): return True
        return False
