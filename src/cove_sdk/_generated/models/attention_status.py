from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AttentionStatus")


@_attrs_define
class AttentionStatus:
    """What the key listener and the VM page's list may show of a signal: that it
    is raised, and since when. Never the text.

        Attributes:
            needs_a_person (bool): Whether the VM has a live "needs a person" signal.
            raised_at (datetime.datetime | None | Unset): When it was first raised (RFC 3339); absent when `needs_a_person`
                is false.
    """

    needs_a_person: bool
    raised_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        needs_a_person = self.needs_a_person

        raised_at: None | str | Unset
        if isinstance(self.raised_at, Unset):
            raised_at = UNSET
        elif isinstance(self.raised_at, datetime.datetime):
            raised_at = self.raised_at.isoformat()
        else:
            raised_at = self.raised_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "needs_a_person": needs_a_person,
            }
        )
        if raised_at is not UNSET:
            field_dict["raised_at"] = raised_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        needs_a_person = d.pop("needs_a_person")

        def _parse_raised_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                raised_at_type_0 = datetime.datetime.fromisoformat(data)

                return raised_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        raised_at = _parse_raised_at(d.pop("raised_at", UNSET))

        attention_status = cls(
            needs_a_person=needs_a_person,
            raised_at=raised_at,
        )

        attention_status.additional_properties = d
        return attention_status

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
