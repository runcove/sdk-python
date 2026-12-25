from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="VmCountResult")


@_attrs_define
class VmCountResult:
    """`POST /users|teams/{scope}/secrets/{key}` and the project-scoped
    equivalent — best-effort fan-out count for a scoped `set`. Named
    `VmCountResult` to match the outgoing hand-written spec's schema name;
    the three scoped `set_*_secret` handlers build the identical body ad hoc
    via `serde_json::json!` (`vm_count`, plus `hosts_not_asked` only when a
    host was not reached) and the client reads it back into this type.

        Attributes:
            vm_count (int): Running, in-scope VMs the value was pushed to (best-effort — no ack).
            hosts_not_asked (list[str] | Unset): The worker hosts holding one of this scope's VMs that could not be reached,
                so those running VMs did not get the change; absent when every such host was reached, and from an older server's
                reply.
    """

    vm_count: int
    hosts_not_asked: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vm_count = self.vm_count

        hosts_not_asked: list[str] | Unset = UNSET
        if not isinstance(self.hosts_not_asked, Unset):
            hosts_not_asked = self.hosts_not_asked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vm_count": vm_count,
            }
        )
        if hosts_not_asked is not UNSET:
            field_dict["hosts_not_asked"] = hosts_not_asked

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        vm_count = d.pop("vm_count")

        hosts_not_asked = cast(list[str], d.pop("hosts_not_asked", UNSET))

        vm_count_result = cls(
            vm_count=vm_count,
            hosts_not_asked=hosts_not_asked,
        )

        vm_count_result.additional_properties = d
        return vm_count_result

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
