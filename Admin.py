from Account import Account
from DisplayBoard import DisplayBoard
from ParkingSpot import ParkingSpot
from Entrance import Entrance
from Exit import Exit
from ParkingLot import ParkingLot

class Admin(Account):
    def add_parking_spot(self, spot: ParkingSpot):
        # Example: call to ParkingLot singleton to add spot
        ParkingLot.get_instance().add_spot(spot)
        print(f"Admin added parking spot: {spot.id}")
        return True

    def add_display_board(self, board: DisplayBoard):
        ParkingLot.get_instance().add_display_board(board)
        print(f"Admin added display board: {board.id}")
        return True

    def add_entrance(self, entrance: Entrance):
        # Let's assume entrance has an 'id' attribute
        ParkingLot.get_instance().entrances[entrance.id] = entrance
        print(f"Admin added entrance: {entrance.id}")
        return True

    def add_exit(self, exit_panel: Exit):
        # Let's assume exit_panel has an 'id' attribute
        ParkingLot.get_instance().exits[exit_panel.id] = exit_panel
        print(f"Admin added exit: {exit_panel.id}")
        return True

    def reset_password(self):
        # You could use a more secure process here!
        self.password = "admin123"
        print(f"Admin password reset for {self.user_name}")
        return True
