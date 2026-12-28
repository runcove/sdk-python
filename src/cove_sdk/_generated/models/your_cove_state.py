from enum import StrEnum


class YourCoveState(StrEnum):
    NOTE = "note"
    OK = "ok"
    TROUBLE = "trouble"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
