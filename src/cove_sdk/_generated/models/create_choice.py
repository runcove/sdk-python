from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="CreateChoice")


@_attrs_define
class CreateChoice:
    """One choice for a new VM, in the words a form shows.

    Attributes:
        flag (str): What `cove new` takes for this choice; empty when it takes nothing.
        id (str):
        note (str): Empty when there is nothing to add.
        title (str):
    """

    flag: str
    id: str
    note: str
    title: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        flag = self.flag

        id = self.id

        note = self.note

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "flag": flag,
                "id": id,
                "note": note,
                "title": title,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        flag = d.pop("flag")

        id = d.pop("id")

        note = d.pop("note")

        title = d.pop("title")

        create_choice = cls(
            flag=flag,
            id=id,
            note=note,
            title=title,
        )

        create_choice.additional_properties = d
        return create_choice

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
