from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="QuotaChoice")


@_attrs_define
class QuotaChoice:
    """One quota a new VM can be charged to.

    Attributes:
        flag (str): What `cove new` takes for this quota: "--team eng"; empty for the
            caller's own.
        full (bool): A figure has run out, so that no VM of any size is let through.
        left (str): What is left of each figure: "vCPUs 6 · RAM 12 GB · disk 50 GB · VMs 2 left".
        team (str): The team's name; empty for the caller's own quota.
        title (str):
        advice (None | str | Unset): What the person can do about a full quota.
        refused (None | str | Unset): Why a VM of the size asked about would be refused; missing when it
            would be let through.
        waits (None | str | Unset): What a form says beside its waiting Create button while this quota is
            the choice; missing when a VM of the size asked about is let through.
    """

    flag: str
    full: bool
    left: str
    team: str
    title: str
    advice: None | str | Unset = UNSET
    refused: None | str | Unset = UNSET
    waits: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        flag = self.flag

        full = self.full

        left = self.left

        team = self.team

        title = self.title

        advice: None | str | Unset
        if isinstance(self.advice, Unset):
            advice = UNSET
        else:
            advice = self.advice

        refused: None | str | Unset
        if isinstance(self.refused, Unset):
            refused = UNSET
        else:
            refused = self.refused

        waits: None | str | Unset
        if isinstance(self.waits, Unset):
            waits = UNSET
        else:
            waits = self.waits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "flag": flag,
                "full": full,
                "left": left,
                "team": team,
                "title": title,
            }
        )
        if advice is not UNSET:
            field_dict["advice"] = advice
        if refused is not UNSET:
            field_dict["refused"] = refused
        if waits is not UNSET:
            field_dict["waits"] = waits

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        flag = d.pop("flag")

        full = d.pop("full")

        left = d.pop("left")

        team = d.pop("team")

        title = d.pop("title")

        def _parse_advice(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        advice = _parse_advice(d.pop("advice", UNSET))

        def _parse_refused(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        refused = _parse_refused(d.pop("refused", UNSET))

        def _parse_waits(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        waits = _parse_waits(d.pop("waits", UNSET))

        quota_choice = cls(
            flag=flag,
            full=full,
            left=left,
            team=team,
            title=title,
            advice=advice,
            refused=refused,
            waits=waits,
        )

        quota_choice.additional_properties = d
        return quota_choice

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
