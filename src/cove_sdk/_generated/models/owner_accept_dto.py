from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vm_access_holder_dto import VmAccessHolderDto


T = TypeVar("T", bound="OwnerAcceptDto")


@_attrs_define
class OwnerAcceptDto:
    """The outcome of accepting an offer.

    Attributes:
        new_owner (str):
        previous_owner (str):
        secrets_redelivery (str): What became of the VM's secrets: `delivered` (the files with the
            previous owner's were removed and the new owner's delivered), `not_running`
            (they are delivered at its next start), `failed` (`secrets_failure`
            says what that means for the VM), or `not_applicable` (this host
            delivers no secrets to the VM: they are off here, or another control
            host made it).
        vm (str): The VM's name.
        who_keeps_access (list[VmAccessHolderDto]): Everyone who can still SSH or exec into the VM now it is the new
            owner's: all of them can read the new owner's own secrets and those of
            all the new owner's teams.
        left_project (bool | Unset): Whether the VM left its project with the transfer: its `project` tag
            was taken off, because the previous and the new owner are not both
            members of that project.
        secrets_failure (None | str | Unset): `previous_owner_may_remain`, whatever `secrets_redelivery` says: Cove
            couldn't confirm that the previous owner's secrets were removed, so
            they may still be in the VM, and that owner revokes the ones that
            matter. So it is for a paused or hibernated VM, which keeps its memory.
            `new_owner_incomplete`, with `failed`: the previous owner's were
            removed, and none or only some of the new owner's are delivered yet;
            Cove is trying again. Missing when the removal was confirmed, by the VM
            or because it is stopped, and nothing else failed; a server that does
            not know this field leaves it out too. The removal is one of files: a
            running program can still hold a secret it had read until the VM is
            stopped and started, so the previous owner changes the ones that matter.
    """

    new_owner: str
    previous_owner: str
    secrets_redelivery: str
    vm: str
    who_keeps_access: list[VmAccessHolderDto]
    left_project: bool | Unset = UNSET
    secrets_failure: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        new_owner = self.new_owner

        previous_owner = self.previous_owner

        secrets_redelivery = self.secrets_redelivery

        vm = self.vm

        who_keeps_access = []
        for who_keeps_access_item_data in self.who_keeps_access:
            who_keeps_access_item = who_keeps_access_item_data.to_dict()
            who_keeps_access.append(who_keeps_access_item)

        left_project = self.left_project

        secrets_failure: None | str | Unset
        if isinstance(self.secrets_failure, Unset):
            secrets_failure = UNSET
        else:
            secrets_failure = self.secrets_failure

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "new_owner": new_owner,
                "previous_owner": previous_owner,
                "secrets_redelivery": secrets_redelivery,
                "vm": vm,
                "who_keeps_access": who_keeps_access,
            }
        )
        if left_project is not UNSET:
            field_dict["left_project"] = left_project
        if secrets_failure is not UNSET:
            field_dict["secrets_failure"] = secrets_failure

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.vm_access_holder_dto import VmAccessHolderDto

        d = dict(src_dict)
        new_owner = d.pop("new_owner")

        previous_owner = d.pop("previous_owner")

        secrets_redelivery = d.pop("secrets_redelivery")

        vm = d.pop("vm")

        who_keeps_access = []
        _who_keeps_access = d.pop("who_keeps_access")
        for who_keeps_access_item_data in _who_keeps_access:
            who_keeps_access_item = VmAccessHolderDto.from_dict(
                who_keeps_access_item_data
            )

            who_keeps_access.append(who_keeps_access_item)

        left_project = d.pop("left_project", UNSET)

        def _parse_secrets_failure(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        secrets_failure = _parse_secrets_failure(d.pop("secrets_failure", UNSET))

        owner_accept_dto = cls(
            new_owner=new_owner,
            previous_owner=previous_owner,
            secrets_redelivery=secrets_redelivery,
            vm=vm,
            who_keeps_access=who_keeps_access,
            left_project=left_project,
            secrets_failure=secrets_failure,
        )

        owner_accept_dto.additional_properties = d
        return owner_accept_dto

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
