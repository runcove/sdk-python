from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_entry import AuditEntry
    from ..models.host_behind import HostBehind


T = TypeVar("T", bound="AuditPage")


@_attrs_define
class AuditPage:
    """A page of audit entries with an optional cursor pointing to the next page.

    Attributes:
        entries (list[AuditEntry]):
        next_cursor (None | str):
        activity_incomplete (bool | Unset): `true` when this page may lack activity, because a host's latest
            activity could not be read or a worker host's own history is not read
            yet. It names no host: an administrator reads which in `hosts_behind`
            and `hosts_unserved`, anyone else gets only this. A page from a daemon
            that predates the field reads as `false`.
        hosts_behind (list[HostBehind] | Unset): Hosts whose latest activity this page may lack, because Cove could not
            read it. Empty when every host is read up to date. A page from a daemon
            that predates the field reads as empty.
        hosts_unserved (list[str] | Unset): Worker hosts whose own event log Cove does not read yet, so a VM on
            one shows only what Cove recorded itself. Not a failure: nothing is
            behind and nothing will catch up until workers serve their logs. A page
            from a daemon that predates the field reads as empty.
    """

    entries: list[AuditEntry]
    next_cursor: None | str
    activity_incomplete: bool | Unset = UNSET
    hosts_behind: list[HostBehind] | Unset = UNSET
    hosts_unserved: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)

        next_cursor: None | str
        next_cursor = self.next_cursor

        activity_incomplete = self.activity_incomplete

        hosts_behind: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.hosts_behind, Unset):
            hosts_behind = []
            for hosts_behind_item_data in self.hosts_behind:
                hosts_behind_item = hosts_behind_item_data.to_dict()
                hosts_behind.append(hosts_behind_item)

        hosts_unserved: list[str] | Unset = UNSET
        if not isinstance(self.hosts_unserved, Unset):
            hosts_unserved = self.hosts_unserved

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entries": entries,
                "next_cursor": next_cursor,
            }
        )
        if activity_incomplete is not UNSET:
            field_dict["activity_incomplete"] = activity_incomplete
        if hosts_behind is not UNSET:
            field_dict["hosts_behind"] = hosts_behind
        if hosts_unserved is not UNSET:
            field_dict["hosts_unserved"] = hosts_unserved

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.audit_entry import AuditEntry
        from ..models.host_behind import HostBehind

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

        activity_incomplete = d.pop("activity_incomplete", UNSET)

        _hosts_behind = d.pop("hosts_behind", UNSET)
        hosts_behind: list[HostBehind] | Unset = UNSET
        if _hosts_behind is not UNSET:
            hosts_behind = []
            for hosts_behind_item_data in _hosts_behind:
                hosts_behind_item = HostBehind.from_dict(hosts_behind_item_data)

                hosts_behind.append(hosts_behind_item)

        hosts_unserved = cast(list[str], d.pop("hosts_unserved", UNSET))

        audit_page = cls(
            entries=entries,
            next_cursor=next_cursor,
            activity_incomplete=activity_incomplete,
            hosts_behind=hosts_behind,
            hosts_unserved=hosts_unserved,
        )

        audit_page.additional_properties = d
        return audit_page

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
