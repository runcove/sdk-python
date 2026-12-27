from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="SaveSavedViewRequest")


@_attrs_define
class SaveSavedViewRequest:
    """Request body of `POST /api/me/saved-views`.

    Attributes:
        name (str): The person's name for the view: 1 to 60 characters after trimming and
            NFC, no control or format characters. Unique per scope ignoring case:
            a name the caller already has replaces that view's filters.
        query (str): The page's filters as a query string (`application/x-www-form-urlencoded`):
            at most 2048 bytes and 64 pairs, no control character. Kept in one order
            and without what is no filter of the page (its position and size, an
            unknown name or `who`), so the answer's `query` may differ from this.
        scope (str): What the view filters. Only `activity` for now.
    """

    name: str
    query: str
    scope: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        query = self.query

        scope = self.scope

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "query": query,
                "scope": scope,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        query = d.pop("query")

        scope = d.pop("scope")

        save_saved_view_request = cls(
            name=name,
            query=query,
            scope=scope,
        )

        return save_saved_view_request
