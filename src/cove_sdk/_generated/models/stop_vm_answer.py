from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="StopVmAnswer")


@_attrs_define
class StopVmAnswer:
    """POST /vms/{name}/stop response body (with its 202).

    Attributes:
        schedules_deletion (bool): Whether this stop schedules the VM's deletion: the VM is set to be
            deleted when it stops and the caller may delete it, so Cove deletes it
            once it is stopped (at once, or after the wait its policy sets).
        message (None | str | Unset): A sentence saying so, for a person to read. Present only when
            `schedules_deletion` is true.
    """

    schedules_deletion: bool
    message: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        schedules_deletion = self.schedules_deletion

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "schedules_deletion": schedules_deletion,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        schedules_deletion = d.pop("schedules_deletion")

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

        stop_vm_answer = cls(
            schedules_deletion=schedules_deletion,
            message=message,
        )

        stop_vm_answer.additional_properties = d
        return stop_vm_answer

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
