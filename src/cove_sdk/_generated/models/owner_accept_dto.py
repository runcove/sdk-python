from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.vm_access_holder_dto import VmAccessHolderDto


T = TypeVar("T", bound="OwnerAcceptDto")


@_attrs_define
class OwnerAcceptDto:
    """The outcome of accepting an offer.

    Attributes:
        new_owner (str):
        previous_owner (str):
        secrets_redelivery (str): What became of the VM's secrets: `delivered` (the previous owner's
            are gone from the guest and the new owner's are in), `not_running`
            (the next start brings them), `failed` (the guest is wiped again at
            its next lifecycle event; none of the new owner's were sent), or
            `not_applicable` (secrets are off on this host).
        vm (str): The VM's name.
        who_keeps_access (list[VmAccessHolderDto]): Everyone who can still SSH or exec into the VM now it is the new
            owner's: the new owner's user-scope secrets reach all of them.
    """

    new_owner: str
    previous_owner: str
    secrets_redelivery: str
    vm: str
    who_keeps_access: list[VmAccessHolderDto]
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

        owner_accept_dto = cls(
            new_owner=new_owner,
            previous_owner=previous_owner,
            secrets_redelivery=secrets_redelivery,
            vm=vm,
            who_keeps_access=who_keeps_access,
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
