from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PeerGuardEntry")


@_attrs_define
class PeerGuardEntry:
    """The state of the nftables table that keeps VMs off the link between hosts.

    Attributes:
        host (str): The host the table is on (`[core] host_id`).
        since (datetime.datetime): Since when the checks have found this state: the daemon's start at the earliest.
        state (str): `in_force`; `not_fully_read` (nftables took the table, but its listing
            could not be read, or not in full); or `not_in_force` (missing or changed,
            and it could not be put back).
        detail (None | str | Unset): Why, when the state is not `in_force`.
        sign_in_address (None | str | Unset): On a host with `[core_peer]`: `checked` when the address its peers sign in
            from is known to lie outside `[network] fleet_vm_block`; `not_checked`
            when the block or a peer's `source` is not set, so nobody knows. Else `null`.
            Take an answer without the field as `not_checked`.
    """

    host: str
    since: datetime.datetime
    state: str
    detail: None | str | Unset = UNSET
    sign_in_address: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        host = self.host

        since = self.since.isoformat()

        state = self.state

        detail: None | str | Unset
        if isinstance(self.detail, Unset):
            detail = UNSET
        else:
            detail = self.detail

        sign_in_address: None | str | Unset
        if isinstance(self.sign_in_address, Unset):
            sign_in_address = UNSET
        else:
            sign_in_address = self.sign_in_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "host": host,
                "since": since,
                "state": state,
            }
        )
        if detail is not UNSET:
            field_dict["detail"] = detail
        if sign_in_address is not UNSET:
            field_dict["sign_in_address"] = sign_in_address

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        host = d.pop("host")

        since = datetime.datetime.fromisoformat(d.pop("since"))

        state = d.pop("state")

        def _parse_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail = _parse_detail(d.pop("detail", UNSET))

        def _parse_sign_in_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sign_in_address = _parse_sign_in_address(d.pop("sign_in_address", UNSET))

        peer_guard_entry = cls(
            host=host,
            since=since,
            state=state,
            detail=detail,
            sign_in_address=sign_in_address,
        )

        peer_guard_entry.additional_properties = d
        return peer_guard_entry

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
