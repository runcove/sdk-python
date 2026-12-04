from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="VmSelfToken")


@_attrs_define
class VmSelfToken:
    """`GET` and `PUT /vms/{name}/self-token` response body: where the VM's own
    token stands. Never the token itself.

        Attributes:
            enabled (bool): The owner switched the VM's own token on.
            live (bool): A token is live now: the VM is up and it was pushed to it.
            delivered (bool | Unset): On a `PUT`: the token reached the VM's guest before the call returned.
                `false` also when the VM is not running; it is pushed when it starts.
            issued_at (None | str | Unset): When the live token was made, as RFC 3339.
    """

    enabled: bool
    live: bool
    delivered: bool | Unset = UNSET
    issued_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        live = self.live

        delivered = self.delivered

        issued_at: None | str | Unset
        if isinstance(self.issued_at, Unset):
            issued_at = UNSET
        else:
            issued_at = self.issued_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "live": live,
            }
        )
        if delivered is not UNSET:
            field_dict["delivered"] = delivered
        if issued_at is not UNSET:
            field_dict["issued_at"] = issued_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        live = d.pop("live")

        delivered = d.pop("delivered", UNSET)

        def _parse_issued_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issued_at = _parse_issued_at(d.pop("issued_at", UNSET))

        vm_self_token = cls(
            enabled=enabled,
            live=live,
            delivered=delivered,
            issued_at=issued_at,
        )

        vm_self_token.additional_properties = d
        return vm_self_token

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
