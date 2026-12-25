from enum import StrEnum


class DesktopFailure(StrEnum):
    INTERNAL = "internal"
    START_FAILED = "start_failed"
    STOP_FAILED = "stop_failed"
    TIMED_OUT = "timed_out"
    VIEWER_FAILED = "viewer_failed"
    VM_UNREACHABLE = "vm_unreachable"

    def __str__(self) -> str:
        return str(self.value)
