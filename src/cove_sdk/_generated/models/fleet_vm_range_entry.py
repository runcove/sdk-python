from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="FleetVmRangeEntry")


@_attrs_define
class FleetVmRangeEntry:
    """What is wrong with one host's VM range, or with what it says of the others',
    in the administrator's host state.

        Attributes:
            detail (str): What is wrong, and the line to add or what else to do.
            host (str): The host it is about; `local` is the one that answers.
            level (str): `error` where the host has VMs that are not kept apart from the VMs of
                another host, else `warning`.
    """

    detail: str
    host: str
    level: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        host = self.host

        level = self.level

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "detail": detail,
                "host": host,
                "level": level,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        detail = d.pop("detail")

        host = d.pop("host")

        level = d.pop("level")

        fleet_vm_range_entry = cls(
            detail=detail,
            host=host,
            level=level,
        )

        fleet_vm_range_entry.additional_properties = d
        return fleet_vm_range_entry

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
