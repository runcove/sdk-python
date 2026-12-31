from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="MoveEnds")


@_attrs_define
class MoveEnds:
    """What a move ends, as its asker may see it.

    Attributes:
        hidden (int): How many more end that the asker may not see.
        items (list[str]): One line for each thing that ends.
        seen (str): Send this back to start the move with exactly this list.
    """

    hidden: int
    items: list[str]
    seen: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hidden = self.hidden

        items = self.items

        seen = self.seen

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hidden": hidden,
                "items": items,
                "seen": seen,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        hidden = d.pop("hidden")

        items = cast(list[str], d.pop("items"))

        seen = d.pop("seen")

        move_ends = cls(
            hidden=hidden,
            items=items,
            seen=seen,
        )

        move_ends.additional_properties = d
        return move_ends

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
