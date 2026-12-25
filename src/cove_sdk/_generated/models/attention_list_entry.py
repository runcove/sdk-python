from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="AttentionListEntry")


@_attrs_define
class AttentionListEntry:
    """One VM with a live signal, as the list shows it: no text.

    Attributes:
        raised_at (datetime.datetime):
        vm_name (str):
    """

    raised_at: datetime.datetime
    vm_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        raised_at = self.raised_at.isoformat()

        vm_name = self.vm_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "raised_at": raised_at,
                "vm_name": vm_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        raised_at = datetime.datetime.fromisoformat(d.pop("raised_at"))

        vm_name = d.pop("vm_name")

        attention_list_entry = cls(
            raised_at=raised_at,
            vm_name=vm_name,
        )

        attention_list_entry.additional_properties = d
        return attention_list_entry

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
