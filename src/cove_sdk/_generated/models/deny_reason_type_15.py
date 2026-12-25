from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.deny_reason_type_15_code import DenyReasonType15Code
from ..types import UNSET, Unset

T = TypeVar("T", bound="DenyReasonType15")


@_attrs_define
class DenyReasonType15:
    """
    Attributes:
        code (DenyReasonType15Code):
        current (int):
        max_ (int):
        team (None | str | Unset): The team the refusal is about. Absent from servers that predate it.
    """

    code: DenyReasonType15Code
    current: int
    max_: int
    team: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        current = self.current

        max_ = self.max_

        team: None | str | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "current": current,
                "max": max_,
            }
        )
        if team is not UNSET:
            field_dict["team"] = team

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        code = DenyReasonType15Code(d.pop("code"))

        current = d.pop("current")

        max_ = d.pop("max")

        def _parse_team(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        deny_reason_type_15 = cls(
            code=code,
            current=current,
            max_=max_,
            team=team,
        )

        deny_reason_type_15.additional_properties = d
        return deny_reason_type_15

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
