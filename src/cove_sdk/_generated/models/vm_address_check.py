from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.unconfirmed_vm_address import UnconfirmedVmAddress


T = TypeVar("T", bound="VmAddressCheck")


@_attrs_define
class VmAddressCheck:
    """The addresses the worker hosts report for their VMs, checked against this
    server's record when asked.

        Attributes:
            hosts_not_checked (list[str]): The worker hosts whose VMs could not be checked, or not in time.
            unconfirmed (list[UnconfirmedVmAddress]): The VMs whose address is not confirmed. The SSH host key of such a VM
                is
                not stored after a start. One at the address of another VM also gets no
                new Warpgate target.
    """

    hosts_not_checked: list[str]
    unconfirmed: list[UnconfirmedVmAddress]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hosts_not_checked = self.hosts_not_checked

        unconfirmed = []
        for unconfirmed_item_data in self.unconfirmed:
            unconfirmed_item = unconfirmed_item_data.to_dict()
            unconfirmed.append(unconfirmed_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hosts_not_checked": hosts_not_checked,
                "unconfirmed": unconfirmed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.unconfirmed_vm_address import (
            UnconfirmedVmAddress,
        )

        d = dict(src_dict)
        hosts_not_checked = cast(list[str], d.pop("hosts_not_checked"))

        unconfirmed = []
        _unconfirmed = d.pop("unconfirmed")
        for unconfirmed_item_data in _unconfirmed:
            unconfirmed_item = UnconfirmedVmAddress.from_dict(unconfirmed_item_data)

            unconfirmed.append(unconfirmed_item)

        vm_address_check = cls(
            hosts_not_checked=hosts_not_checked,
            unconfirmed=unconfirmed,
        )

        vm_address_check.additional_properties = d
        return vm_address_check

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
