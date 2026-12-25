from enum import StrEnum


class AuditFacetColumn(StrEnum):
    KEY = "key"
    KIND = "kind"
    TIME = "time"
    USER = "user"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
