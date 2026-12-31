from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="TeamMemberRoleResponse")


@_attrs_define
class TeamMemberRoleResponse:
    """The answer to setting a member's role.

    Attributes:
        changed (bool): False when the member already had that role: nothing changed and no
            audit row was written.
        reverted_vms (list[str]): The names of the VMs the change returned from the team to the person.
            A demotion to viewer returns every VM they had counted to the team;
            the audit row names those and the ones in `vms_left`. Promotion back to member returns
            none to the team.
        team_keys_minted (list[str]): The ids of the active, unexpired team keys this person minted for this
            team, when the change ended their admin role. They keep working.
        vms_left (list[str] | Unset): The names of those that could not be returned yet and still count to
            the team. The role has changed all the same; Cove goes on trying.
            Absent from an older server, which refuses the change instead.
    """

    changed: bool
    reverted_vms: list[str]
    team_keys_minted: list[str]
    vms_left: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        changed = self.changed

        reverted_vms = self.reverted_vms

        team_keys_minted = self.team_keys_minted

        vms_left: list[str] | Unset = UNSET
        if not isinstance(self.vms_left, Unset):
            vms_left = self.vms_left

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "changed": changed,
                "reverted_vms": reverted_vms,
                "team_keys_minted": team_keys_minted,
            }
        )
        if vms_left is not UNSET:
            field_dict["vms_left"] = vms_left

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        changed = d.pop("changed")

        reverted_vms = cast(list[str], d.pop("reverted_vms"))

        team_keys_minted = cast(list[str], d.pop("team_keys_minted"))

        vms_left = cast(list[str], d.pop("vms_left", UNSET))

        team_member_role_response = cls(
            changed=changed,
            reverted_vms=reverted_vms,
            team_keys_minted=team_keys_minted,
            vms_left=vms_left,
        )

        team_member_role_response.additional_properties = d
        return team_member_role_response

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
