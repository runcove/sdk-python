from enum import StrEnum


class UnknownPortDropState(StrEnum):
    NOT_APPLICABLE = "not_applicable"
    OFF = "off"
    ON = "on"

    def __str__(self) -> str:
        return str(self.value)
