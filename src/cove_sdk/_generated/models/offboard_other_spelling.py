from enum import StrEnum


class OffboardOtherSpelling(StrEnum):
    HELD = "held"
    UNCHECKED = "unchecked"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
