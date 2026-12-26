from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="UnconfirmedVmAddress")


@_attrs_define
class UnconfirmedVmAddress:
    """One VM whose address is not confirmed.

    Attributes:
        host (str): The worker host the VM is on.
        vm_name (str):
        other_vm_id (None | str | Unset): The VM at the same address. `null` when there is none and the host
            reports another address than this server has on record.
        other_vm_name (None | str | Unset): That VM's name, when this server has it on record.
    """

    host: str
    vm_name: str
    other_vm_id: None | str | Unset = UNSET
    other_vm_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        host = self.host

        vm_name = self.vm_name

        other_vm_id: None | str | Unset
        if isinstance(self.other_vm_id, Unset):
            other_vm_id = UNSET
        else:
            other_vm_id = self.other_vm_id

        other_vm_name: None | str | Unset
        if isinstance(self.other_vm_name, Unset):
            other_vm_name = UNSET
        else:
            other_vm_name = self.other_vm_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "host": host,
                "vm_name": vm_name,
            }
        )
        if other_vm_id is not UNSET:
            field_dict["other_vm_id"] = other_vm_id
        if other_vm_name is not UNSET:
            field_dict["other_vm_name"] = other_vm_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        host = d.pop("host")

        vm_name = d.pop("vm_name")

        def _parse_other_vm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        other_vm_id = _parse_other_vm_id(d.pop("other_vm_id", UNSET))

        def _parse_other_vm_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        other_vm_name = _parse_other_vm_name(d.pop("other_vm_name", UNSET))

        unconfirmed_vm_address = cls(
            host=host,
            vm_name=vm_name,
            other_vm_id=other_vm_id,
            other_vm_name=other_vm_name,
        )

        unconfirmed_vm_address.additional_properties = d
        return unconfirmed_vm_address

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
