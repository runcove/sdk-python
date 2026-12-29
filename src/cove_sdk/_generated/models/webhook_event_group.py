from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.webhook_event_kind import WebhookEventKind


T = TypeVar("T", bound="WebhookEventGroup")


@_attrs_define
class WebhookEventGroup:
    """A group of events a webhook can hold.

    Attributes:
        count (int): How many events it holds on this server today.
        events (list[WebhookEventKind]):
        name (str): Its name, as `event_groups` takes it.
        title (str): Its name as a heading.
    """

    count: int
    events: list[WebhookEventKind]
    name: str
    title: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.to_dict()
            events.append(events_item)

        name = self.name

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
                "events": events,
                "name": name,
                "title": title,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.webhook_event_kind import WebhookEventKind

        d = dict(src_dict)
        count = d.pop("count")

        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = WebhookEventKind.from_dict(events_item_data)

            events.append(events_item)

        name = d.pop("name")

        title = d.pop("title")

        webhook_event_group = cls(
            count=count,
            events=events,
            name=name,
            title=title,
        )

        webhook_event_group.additional_properties = d
        return webhook_event_group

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
