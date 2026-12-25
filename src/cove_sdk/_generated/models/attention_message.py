from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="AttentionMessage")


@_attrs_define
class AttentionMessage:
    """A signal with its text and who raised it: what the web app's card shows.
    Read only through [`CoveService::read_attention`], never on the key
    listener.

        Attributes:
            expires_at (datetime.datetime):
            key_id (str): The key's id (`app_...` for a connected app).
            key_label (str): The key's label (a connected app's name); empty when none is known.
            raised_at (datetime.datetime):
            raised_by (str): The owner of the key that raised it.
            reason (str): The agent's line, untrusted: show it as escaped plain text.
    """

    expires_at: datetime.datetime
    key_id: str
    key_label: str
    raised_at: datetime.datetime
    raised_by: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires_at = self.expires_at.isoformat()

        key_id = self.key_id

        key_label = self.key_label

        raised_at = self.raised_at.isoformat()

        raised_by = self.raised_by

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "expires_at": expires_at,
                "key_id": key_id,
                "key_label": key_label,
                "raised_at": raised_at,
                "raised_by": raised_by,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        key_id = d.pop("key_id")

        key_label = d.pop("key_label")

        raised_at = datetime.datetime.fromisoformat(d.pop("raised_at"))

        raised_by = d.pop("raised_by")

        reason = d.pop("reason")

        attention_message = cls(
            expires_at=expires_at,
            key_id=key_id,
            key_label=key_label,
            raised_at=raised_at,
            raised_by=raised_by,
            reason=reason,
        )

        attention_message.additional_properties = d
        return attention_message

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
