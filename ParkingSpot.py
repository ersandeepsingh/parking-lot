class ParkingSpot:
    def __init__(self, id_):
        self.id = id_
        self.is_free = True
        self.vehicle = None

    def assign_vehicle(self, v):
        raise NotImplementedError

    def remove_vehicle(self):
        if not self.is_free and self.vehicle:
            print(f"Slot {self.id} freed (was {self.vehicle.license_no})")
            self.vehicle = None
            self.is_free = True
            return True
        return False

    def get_id(self):
        return self.id