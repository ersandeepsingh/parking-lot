from enum import Enum, auto

class AccountStatus(Enum):
    ACTIVE = auto()
    CLOSED = auto()
    CANCELED = auto()
    BLOCKLISTED = auto()
    NONE = auto()