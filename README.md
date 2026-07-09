# Parking Lot System

A low-level design (LLD) implementation of a **Parking Lot Management System** in Python. This project models a real-world parking lot using object-oriented principles — supporting multiple vehicle types, different parking spot sizes, ticketing, fee calculation, and payments.

## Features

- **Multiple vehicle types** — Car, Van, Truck, and Motorcycle.
- **Different spot types** — Compact, Large, Accessible, and Motorcycle spots.
- **Automatic spot allocation** — vehicles are matched to compatible spots on entry.
- **Ticketing system** — a `ParkingTicket` is issued on entry and validated on exit.
- **Time-based fee calculation** — hourly parking rates via `ParkingRate`.
- **Payments** — supports `Cash` and `CreditCard` (auto-selected based on fee amount).
- **Display board** — shows free slots grouped by spot type.
- **Singleton `ParkingLot`** — a single shared parking lot instance.
- **Admin support** — add spots, display boards, entrances, and exits.

## Project Structure

| Category | Files |
|----------|-------|
| Core | `ParkingLot.py`, `ParkingSpot.py`, `ParkingTicket.py`, `ParkingRate.py` |
| Spot types | `Compact.py`, `Large.py`, `Accessible.py`, `MotorcycleSpot.py` |
| Vehicles | `Vehicle.py`, `Car.py`, `Van.py`, `Truck.py`, `Motorcycle.py` |
| Entry / Exit | `Entrance.py`, `Exit.py`, `DisplayBoard.py` |
| Payments | `Payment.py`, `Cash.py`, `CreditCard.py`, `PaymentStatus.py` |
| Accounts | `Person.py`, `Account.py`, `AccountStatus.py`, `Admin.py`, `Address.py` |
| Enums / Status | `TicketStatus.py` |
| Entry point | `Driver.py` |

## Requirements

- Python 3.8 or higher

No external dependencies are required — the project uses only the Python standard library.

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/ersandeepsingh/parking-lot.git
cd parking-lot
```

2. Run the demo driver:

```bash
python Driver.py
```

The `Driver.py` script runs a demonstration covering several scenarios:

1. A customer enters and parks a car.
2. The customer exits and pays for the parking.
3. Multiple vehicles enter until the lot fills up, and further entries are rejected.

## Example Output

```
====================== PARKING LOT SYSTEM DEMO ======================

→→→ SCENARIO 1: Customer enters and parks a car

-> Car KA-01-HH-1234 arrives at entrance
Ticket issued: 1000
...
```

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
