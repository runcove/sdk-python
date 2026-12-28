from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.your_cove_state import YourCoveState

T = TypeVar("T", bound="YourCoveLight")


@_attrs_define
class YourCoveLight:
    """One thing the caller needs of cove.

    Attributes:
        id (str):
        name (str): What a person calls it: "Reaching your VMs".
        read_at (datetime.datetime): When what this light says was read.
        says (str): One of cove's own sentences, word for word. Where it names VMs it holds
            `{vms}`, and `vms` has the names, so nobody looks for one in a text.
        state (YourCoveState):
        vms (list[str]): The caller's own VMs that `says` is about, at most three.
    """

    id: str
    name: str
    read_at: datetime.datetime
    says: str
    state: YourCoveState
    vms: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        read_at = self.read_at.isoformat()

        says = self.says

        state = self.state.value

        vms = self.vms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "read_at": read_at,
                "says": says,
                "state": state,
                "vms": vms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        read_at = datetime.datetime.fromisoformat(d.pop("read_at"))

        says = d.pop("says")

        state = YourCoveState(d.pop("state"))

        vms = cast(list[str], d.pop("vms"))

        your_cove_light = cls(
            id=id,
            name=name,
            read_at=read_at,
            says=says,
            state=state,
            vms=vms,
        )

        your_cove_light.additional_properties = d
        return your_cove_light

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
