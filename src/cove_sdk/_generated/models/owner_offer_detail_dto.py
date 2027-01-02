from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.owner_offer_dto import OwnerOfferDto
    from ..models.vm_access_holder_dto import VmAccessHolderDto


T = TypeVar("T", bound="OwnerOfferDetailDto")


@_attrs_define
class OwnerOfferDetailDto:
    """What `GET /api/vms/{name}/owner-offer` answers for the recipient: the
    offer, and who still reaches the VM once it is theirs, so they know who
    will be able to read their own secrets and those of all their teams.

        Attributes:
            offer (OwnerOfferDto): A pending offer of a team VM to another member of its team: nothing has
                changed hands. The recipient accepts it, or it lapses.
            who_keeps_access (list[VmAccessHolderDto]): Everyone who would still reach the VM after the transfer.
            leaves_project (bool | Unset): Whether the VM leaves its project with the transfer, as things stand
                now: it has a `project` tag, and the owner and the recipient are not
                both members of that project.
    """

    offer: OwnerOfferDto
    who_keeps_access: list[VmAccessHolderDto]
    leaves_project: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offer = self.offer.to_dict()

        who_keeps_access = []
        for who_keeps_access_item_data in self.who_keeps_access:
            who_keeps_access_item = who_keeps_access_item_data.to_dict()
            who_keeps_access.append(who_keeps_access_item)

        leaves_project = self.leaves_project

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offer": offer,
                "who_keeps_access": who_keeps_access,
            }
        )
        if leaves_project is not UNSET:
            field_dict["leaves_project"] = leaves_project

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.owner_offer_dto import OwnerOfferDto
        from ..models.vm_access_holder_dto import VmAccessHolderDto

        d = dict(src_dict)
        offer = OwnerOfferDto.from_dict(d.pop("offer"))

        who_keeps_access = []
        _who_keeps_access = d.pop("who_keeps_access")
        for who_keeps_access_item_data in _who_keeps_access:
            who_keeps_access_item = VmAccessHolderDto.from_dict(
                who_keeps_access_item_data
            )

            who_keeps_access.append(who_keeps_access_item)

        leaves_project = d.pop("leaves_project", UNSET)

        owner_offer_detail_dto = cls(
            offer=offer,
            who_keeps_access=who_keeps_access,
            leaves_project=leaves_project,
        )

        owner_offer_detail_dto.additional_properties = d
        return owner_offer_detail_dto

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
