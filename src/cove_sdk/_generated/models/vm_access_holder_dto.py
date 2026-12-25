from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="VmAccessHolderDto")


@_attrs_define
class VmAccessHolderDto:
    """One person or group who can still SSH into or run commands in a VM after
    it changes hands.

        Attributes:
            kind (str): `previous_owner`, `team_admin`, `team_member`, `fleet_admin`,
                `shared_user` or `team_share`.
            name (str): A username, or a team's name for `team_share`.
            role (str): The role the person or team holds on the VM (`admin`, `user`, ...).
    """

    kind: str
    name: str
    role: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        name = self.name

        role = self.role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "name": name,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = d.pop("kind")

        name = d.pop("name")

        role = d.pop("role")

        vm_access_holder_dto = cls(
            kind=kind,
            name=name,
            role=role,
        )

        vm_access_holder_dto.additional_properties = d
        return vm_access_holder_dto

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
