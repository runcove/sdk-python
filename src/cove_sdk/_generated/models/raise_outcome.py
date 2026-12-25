from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="RaiseOutcome")


@_attrs_define
class RaiseOutcome:
    """What a raise did, for the handler's answer.

    Attributes:
        expires_at (datetime.datetime): The signal's expiry after this raise.
        refreshed (bool): The text was the one already shown: the expiry moved, and `raised_by` and
            the key now belong to this raiser.
    """

    expires_at: datetime.datetime
    refreshed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires_at = self.expires_at.isoformat()

        refreshed = self.refreshed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "expires_at": expires_at,
                "refreshed": refreshed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        refreshed = d.pop("refreshed")

        raise_outcome = cls(
            expires_at=expires_at,
            refreshed=refreshed,
        )

        raise_outcome.additional_properties = d
        return raise_outcome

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
