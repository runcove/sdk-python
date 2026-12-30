from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="AuditConnections")


@_attrs_define
class AuditConnections:
    """The SSH connections an entry stands for. An entry is never changed once
    written, so what comes later, an end and further connections, is here.

        Attributes:
            count (int): How many there are, at least one. The entry's `at` is about the first.
            last_ended_at (datetime.datetime | None): When the last of them ended. Null while one is open (`open` above 0),
                and
                null with `open` 0 when the end is not known: the gateway deleted its
                record before the server read it, or that record cannot be read. Do not
                show such a connection as open.
            open_ (int): How many of them are still open.
    """

    count: int
    last_ended_at: datetime.datetime | None
    open_: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        last_ended_at: None | str
        if isinstance(self.last_ended_at, datetime.datetime):
            last_ended_at = self.last_ended_at.isoformat()
        else:
            last_ended_at = self.last_ended_at

        open_ = self.open_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
                "last_ended_at": last_ended_at,
                "open": open_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        count = d.pop("count")

        def _parse_last_ended_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_ended_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_ended_at = _parse_last_ended_at(d.pop("last_ended_at"))

        open_ = d.pop("open")

        audit_connections = cls(
            count=count,
            last_ended_at=last_ended_at,
            open_=open_,
        )

        audit_connections.additional_properties = d
        return audit_connections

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
