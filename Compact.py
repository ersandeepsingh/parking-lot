from ParkingSpot import ParkingSpot

class Compact(ParkingSpot):
    def assign_vehicle(self, v):
        if self.is_free:
            print(f"Allocated Compact slot {self.id} to {v.license_no}")
            self.vehicle = v
            self.is_free = False
            return True
        return False