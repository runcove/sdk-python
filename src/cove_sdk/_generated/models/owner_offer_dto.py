from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="OwnerOfferDto")


@_attrs_define
class OwnerOfferDto:
    """A pending offer of a team VM to another member of its team: nothing has
    changed hands. The recipient accepts it, or it lapses.

        Attributes:
            expires_at (str): RFC 3339, UTC. After it the offer is void.
            from_ (str): The VM's owner when the offer was made, and still its owner until the
                recipient accepts.
            notice (str): What the offerer must know: whatever was copied out of the VM cannot be
                recalled by the transfer, so anything that matters is rotated.
            offered_at (str): RFC 3339, UTC.
            offered_by (str): Who made the offer: the owner, a fleet administrator or an admin of the
                team.
            team (str): The team the VM is attributed to.
            to (str): The member of the team the VM is offered to.
            vm (str): The VM's name.
    """

    expires_at: str
    from_: str
    notice: str
    offered_at: str
    offered_by: str
    team: str
    to: str
    vm: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires_at = self.expires_at

        from_ = self.from_

        notice = self.notice

        offered_at = self.offered_at

        offered_by = self.offered_by

        team = self.team

        to = self.to

        vm = self.vm

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "expires_at": expires_at,
                "from": from_,
                "notice": notice,
                "offered_at": offered_at,
                "offered_by": offered_by,
                "team": team,
                "to": to,
                "vm": vm,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        expires_at = d.pop("expires_at")

        from_ = d.pop("from")

        notice = d.pop("notice")

        offered_at = d.pop("offered_at")

        offered_by = d.pop("offered_by")

        team = d.pop("team")

        to = d.pop("to")

        vm = d.pop("vm")

        owner_offer_dto = cls(
            expires_at=expires_at,
            from_=from_,
            notice=notice,
            offered_at=offered_at,
            offered_by=offered_by,
            team=team,
            to=to,
            vm=vm,
        )

        owner_offer_dto.additional_properties = d
        return owner_offer_dto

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
