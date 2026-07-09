from ParkingSpot import ParkingSpot

class MotorcycleSpot(ParkingSpot):
    def assign_vehicle(self, v):
        if self.is_free:
            print(f"Allocated Motorcycle slot {self.id} to {v.license_no}")
            self.vehicle = v
            self.is_free = False
            return True
        return False