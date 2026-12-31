from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="OpenEnd")


@_attrs_define
class OpenEnd:
    """Something a change ended that is still not confirmed as ended
    (`open_ends` in the system status): it may still be in use.

        Attributes:
            feature (str): The part of cove that has not confirmed it (`power`, `public_access`,
                ...). More may be added.
            open_minutes (int): Whole minutes since the change.
            vm (None | str | Unset): The VM's name, or its ID when no record has a name for it. Absent when
                it is not known which VMs it is about: it may be any.
    """

    feature: str
    open_minutes: int
    vm: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        feature = self.feature

        open_minutes = self.open_minutes

        vm: None | str | Unset
        if isinstance(self.vm, Unset):
            vm = UNSET
        else:
            vm = self.vm

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "feature": feature,
                "open_minutes": open_minutes,
            }
        )
        if vm is not UNSET:
            field_dict["vm"] = vm

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        feature = d.pop("feature")

        open_minutes = d.pop("open_minutes")

        def _parse_vm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vm = _parse_vm(d.pop("vm", UNSET))

        open_end = cls(
            feature=feature,
            open_minutes=open_minutes,
            vm=vm,
        )

        open_end.additional_properties = d
        return open_end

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
