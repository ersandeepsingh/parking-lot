from enum import Enum, auto

class TicketStatus(Enum):
    ISSUED = auto()
    IN_USE = auto()
    PAID = auto()
    VALIDATED = auto()
    CANCELED = auto()
    REFUNDED = auto()