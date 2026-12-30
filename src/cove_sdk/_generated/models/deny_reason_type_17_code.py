from enum import StrEnum


class DenyReasonType17Code(StrEnum):
    HOST_CANNOT_BACK_GROW = "host_cannot_back_grow"

    def __str__(self) -> str:
        return str(self.value)
