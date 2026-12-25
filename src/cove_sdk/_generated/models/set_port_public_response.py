from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetPortPublicResponse")


@_attrs_define
class SetPortPublicResponse:
    """PUT /vms/{name}/ports/{port}/public response body. Published as
    `SetPortPublicResponse`.

        Attributes:
            warnings (list[str] | Unset): Things the person should know about a change that went ahead anyway.
                When a port was made private but its gateway target could not be
                updated, a warning that the port may still be open at the gateway and
                to make it private again. Absent when there are none.
    """

    warnings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        warnings = cast(list[str], d.pop("warnings", UNSET))

        set_port_public_response = cls(
            warnings=warnings,
        )

        set_port_public_response.additional_properties = d
        return set_port_public_response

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
