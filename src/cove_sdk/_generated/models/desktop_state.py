from enum import StrEnum


class DesktopState(StrEnum):
    FAILED = "failed"
    OFF = "off"
    ON = "on"
    STARTING = "starting"
    STOPPING = "stopping"

    def __str__(self) -> str:
        return str(self.value)
