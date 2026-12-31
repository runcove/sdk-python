from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="OffboardTeam")


@_attrs_define
class OffboardTeam:
    """The outcome of leaving one team.

    Attributes:
        ok (bool):
        team (str): The team's name.
        error (None | str | Unset): Why leaving failed, when `ok` is false.
        left_without_admin (bool | Unset): With `[teams] member_rights` on: the person was the team's only admin
            and the team has none now (in a dry run: would have none). Offboarding
            is never refused for it, so this names the teams to give a new admin.
            Absent when false.
        vms_left (list[str] | Unset): The names of the person's own VMs that still count to the team. The
            person has left it all the same; Cove goes on trying to give them back.
            Absent when there is none.
    """

    ok: bool
    team: str
    error: None | str | Unset = UNSET
    left_without_admin: bool | Unset = UNSET
    vms_left: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ok = self.ok

        team = self.team

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        left_without_admin = self.left_without_admin

        vms_left: list[str] | Unset = UNSET
        if not isinstance(self.vms_left, Unset):
            vms_left = self.vms_left

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ok": ok,
                "team": team,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if left_without_admin is not UNSET:
            field_dict["left_without_admin"] = left_without_admin
        if vms_left is not UNSET:
            field_dict["vms_left"] = vms_left

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        ok = d.pop("ok")

        team = d.pop("team")

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        left_without_admin = d.pop("left_without_admin", UNSET)

        vms_left = cast(list[str], d.pop("vms_left", UNSET))

        offboard_team = cls(
            ok=ok,
            team=team,
            error=error,
            left_without_admin=left_without_admin,
            vms_left=vms_left,
        )

        offboard_team.additional_properties = d
        return offboard_team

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
