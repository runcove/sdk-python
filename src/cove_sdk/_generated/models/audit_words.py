from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="AuditWords")


@_attrs_define
class AuditWords:
    """One audit row in words, for the person who reads it. Any of these texts may change at any
    time, in any release: show them to people, and let programs use the row's own fields.

        Attributes:
            key (None | str): The key it was done with, by its short id, or else what `via` says; null when the row says
                nothing.
            key_note (None | str): "personal key" or "team key"; null when it was not done with a key.
            kind_group (None | str): The label of the kind's group ("Lifecycle"); null for a kind in no group.
            via (None | str): How it was done ("web session", "API key 7c19e2a4…"); null when the row says nothing.
            what (str): What was done ("stopped it"); a kind without words of its own reads as its name.
            who (str): Who did it: "you", a username, "team key", "actor purged" or "the system".
            who_is_you (bool): The reader did it themselves.
    """

    key: None | str
    key_note: None | str
    kind_group: None | str
    via: None | str
    what: str
    who: str
    who_is_you: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key: None | str
        key = self.key

        key_note: None | str
        key_note = self.key_note

        kind_group: None | str
        kind_group = self.kind_group

        via: None | str
        via = self.via

        what = self.what

        who = self.who

        who_is_you = self.who_is_you

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "key_note": key_note,
                "kind_group": kind_group,
                "via": via,
                "what": what,
                "who": who,
                "who_is_you": who_is_you,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key = _parse_key(d.pop("key"))

        def _parse_key_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key_note = _parse_key_note(d.pop("key_note"))

        def _parse_kind_group(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        kind_group = _parse_kind_group(d.pop("kind_group"))

        def _parse_via(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        via = _parse_via(d.pop("via"))

        what = d.pop("what")

        who = d.pop("who")

        who_is_you = d.pop("who_is_you")

        audit_words = cls(
            key=key,
            key_note=key_note,
            kind_group=kind_group,
            via=via,
            what=what,
            who=who,
            who_is_you=who_is_you,
        )

        audit_words.additional_properties = d
        return audit_words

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
