from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.unknown_port_drop_state import UnknownPortDropState
from ..types import UNSET, Unset

T = TypeVar("T", bound="UnknownPortDrop")


@_attrs_define
class UnknownPortDrop:
    """The drop for ports on cove's bridge that are neither registered nor in
    `[network] trusted_ports`, as the last pass (every minute) found it.

        Attributes:
            state (UnknownPortDropState): Whether frames from ports cove doesn't know are dropped on its bridge.
            ports (list[str] | Unset): The ports concerned: dropped while the state is `on`, keeping it off
                while it is `off`.
            reason (None | str | Unset): Why it is off, or what else needs attention.
    """

    state: UnknownPortDropState
    ports: list[str] | Unset = UNSET
    reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        ports: list[str] | Unset = UNSET
        if not isinstance(self.ports, Unset):
            ports = self.ports

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
            }
        )
        if ports is not UNSET:
            field_dict["ports"] = ports
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        state = UnknownPortDropState(d.pop("state"))

        ports = cast(list[str], d.pop("ports", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        unknown_port_drop = cls(
            state=state,
            ports=ports,
            reason=reason,
        )

        unknown_port_drop.additional_properties = d
        return unknown_port_drop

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
