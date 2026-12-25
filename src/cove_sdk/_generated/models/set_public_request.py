from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetPublicRequest")


@_attrs_define
class SetPublicRequest:
    """
    Attributes:
        public (bool):
        allow_desktop (bool | Unset): Names the desktop: port 80 public on a VM whose guest has the desktop is refused
            (422 `port_not_allowed`) unless this is `true` and the caller also
            holds the shell right (an API key also `vms:exec`). The override is
            audited. It lets a desktop VM's port 80 be published while no
            desktop session is running; while the desktop is starting, on or
            failed port 80 stays refused (422 `port_not_allowed`) whatever this
            says. Default `false`.
    """

    public: bool
    allow_desktop: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public = self.public

        allow_desktop = self.allow_desktop

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "public": public,
            }
        )
        if allow_desktop is not UNSET:
            field_dict["allow_desktop"] = allow_desktop

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        public = d.pop("public")

        allow_desktop = d.pop("allow_desktop", UNSET)

        set_public_request = cls(
            public=public,
            allow_desktop=allow_desktop,
        )

        set_public_request.additional_properties = d
        return set_public_request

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
