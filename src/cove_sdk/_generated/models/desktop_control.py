from enum import StrEnum


class DesktopControl(StrEnum):
    NONE = "none"
    PERSON = "person"
    RETURNING = "returning"

    def __str__(self) -> str:
        return str(self.value)
