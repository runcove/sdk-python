from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="DisputedName")


@_attrs_define
class DisputedName:
    """A VM name an admin bulk call or retimeout left out because two hosts
    claimed it and the record did not settle which one holds it. Only that
    entry on `host` was left out: the host's other VMs were listed and acted
    on like any other, unlike a host in `skipped_hosts`, none of whose VMs was
    touched.

        Attributes:
            host (str): The host whose entry for the name was dropped.
            name (str): The VM name that was left out.
    """

    host: str
    name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        host = self.host

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "host": host,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        host = d.pop("host")

        name = d.pop("name")

        disputed_name = cls(
            host=host,
            name=name,
        )

        disputed_name.additional_properties = d
        return disputed_name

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
