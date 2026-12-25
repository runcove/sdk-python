from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_entry import AuditEntry


T = TypeVar("T", bound="TeamActivityPage")


@_attrs_define
class TeamActivityPage:
    """A page of one team's activity (`GET /api/teams/{name}/activity`), newest
    first, with a cursor to the next.

        Attributes:
            entries (list[AuditEntry]): The rows the caller may read. A team admin's view of other people's
                rows has no `source_ip`, `actor_key_id`, `request_id` or reason.
            next_cursor (None | str):
            hidden_count (int | Unset): For a team member: how many rows of the team (one total for the team,
                which no filter, cursor or time bound moves) only a team admin may read (about keys, membership and quota, or
                about
                VMs they may not reach). Only that one number, never their kind or
                time. Always 0 for a team admin and for a Cove admin.
    """

    entries: list[AuditEntry]
    next_cursor: None | str
    hidden_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)

        next_cursor: None | str
        next_cursor = self.next_cursor

        hidden_count = self.hidden_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entries": entries,
                "next_cursor": next_cursor,
            }
        )
        if hidden_count is not UNSET:
            field_dict["hidden_count"] = hidden_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.audit_entry import AuditEntry

        d = dict(src_dict)
        entries = []
        _entries = d.pop("entries")
        for entries_item_data in _entries:
            entries_item = AuditEntry.from_dict(entries_item_data)

            entries.append(entries_item)

        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        hidden_count = d.pop("hidden_count", UNSET)

        team_activity_page = cls(
            entries=entries,
            next_cursor=next_cursor,
            hidden_count=hidden_count,
        )

        team_activity_page.additional_properties = d
        return team_activity_page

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
