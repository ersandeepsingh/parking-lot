from ParkingLot import ParkingLot

class Entrance:
    def __init__(self, id_):
        self.id = id_

    def get_ticket(self, v):
        return ParkingLot.get_instance().park_vehicle(v)