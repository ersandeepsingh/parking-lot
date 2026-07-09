class ParkingRate:
    def calculate(self, hours, vehicle, spot):
        hrs = int(-(-hours // 1))  # Ceiling division
        fee = 0
        if hrs >= 1: fee += 4
        if hrs >= 2: fee += 3.5
        if hrs >= 3: fee += 3.5
        if hrs > 3: fee += (hrs - 3) * 2.5
        return fee