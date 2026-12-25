from enum import StrEnum


class VmReach(StrEnum):
    SHARED = "shared"
    TEAM = "team"
    UNKNOWN = "unknown"
    YOURS = "yours"

    def __str__(self) -> str:
        return str(self.value)
