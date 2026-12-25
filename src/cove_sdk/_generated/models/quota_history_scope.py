from enum import StrEnum


class QuotaHistoryScope(StrEnum):
    TEAM = "team"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
