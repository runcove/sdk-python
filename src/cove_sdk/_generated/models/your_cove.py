from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.your_cove_light import YourCoveLight


T = TypeVar("T", bound="YourCove")


@_attrs_define
class YourCove:
    """What the caller needs of cove, one light for each thing, and in `title` and
    `lead` what they come to.

        Attributes:
            lead (str):
            lights (list[YourCoveLight]): Always the same five, in the same order: `signing_in`, `reaching`,
                `running`, `creating`, `pausing`.
            title (str):
    """

    lead: str
    lights: list[YourCoveLight]
    title: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lead = self.lead

        lights = []
        for lights_item_data in self.lights:
            lights_item = lights_item_data.to_dict()
            lights.append(lights_item)

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "lead": lead,
                "lights": lights,
                "title": title,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.your_cove_light import YourCoveLight

        d = dict(src_dict)
        lead = d.pop("lead")

        lights = []
        _lights = d.pop("lights")
        for lights_item_data in _lights:
            lights_item = YourCoveLight.from_dict(lights_item_data)

            lights.append(lights_item)

        title = d.pop("title")

        your_cove = cls(
            lead=lead,
            lights=lights,
            title=title,
        )

        your_cove.additional_properties = d
        return your_cove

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
