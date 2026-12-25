from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="SavedView")


@_attrs_define
class SavedView:
    """One saved view.

    Attributes:
        created_at (datetime.datetime):
        id (str): The view's id (UUID v7).
        name (str): The person's name for it, unique per scope ignoring case.
        query (str): The filters, as the page's query string (`application/x-www-form-urlencoded`).
        scope (str): What the view filters: `activity`.
        updated_at (datetime.datetime):
    """

    created_at: datetime.datetime
    id: str
    name: str
    query: str
    scope: str
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        id = self.id

        name = self.name

        query = self.query

        scope = self.scope

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "name": name,
                "query": query,
                "scope": scope,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = d.pop("id")

        name = d.pop("name")

        query = d.pop("query")

        scope = d.pop("scope")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        saved_view = cls(
            created_at=created_at,
            id=id,
            name=name,
            query=query,
            scope=scope,
            updated_at=updated_at,
        )

        saved_view.additional_properties = d
        return saved_view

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
