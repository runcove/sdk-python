from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.quota_history_scope import QuotaHistoryScope
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quota_history_day import QuotaHistoryDay
    from ..models.quota_limit_change import QuotaLimitChange


T = TypeVar("T", bound="QuotaHistory")


@_attrs_define
class QuotaHistory:
    """`GET /api/quotas/history`: one quota's daily peaks and limit changes over
    the last 30 or 90 UTC days. A day with no sample has no row.

        Attributes:
            daily (list[QuotaHistoryDay]): One row per day sampled in the window, oldest first.
            days (int): The window asked for: 30 or 90.
            id (str): The username or team id asked about.
            limit_changes (list[QuotaLimitChange]): Every change to the quota's override in the window, oldest first.
            scope (QuotaHistoryScope): Whose quota a history read is about: a person's own envelope (named by
                username) or a team's (named by team id).
            history_since (None | str | Unset): The first day (`YYYY-MM-DD`, UTC) held for this quota, inside the
                window or not; `null` when nothing is held yet.
    """

    daily: list[QuotaHistoryDay]
    days: int
    id: str
    limit_changes: list[QuotaLimitChange]
    scope: QuotaHistoryScope
    history_since: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        daily = []
        for daily_item_data in self.daily:
            daily_item = daily_item_data.to_dict()
            daily.append(daily_item)

        days = self.days

        id = self.id

        limit_changes = []
        for limit_changes_item_data in self.limit_changes:
            limit_changes_item = limit_changes_item_data.to_dict()
            limit_changes.append(limit_changes_item)

        scope = self.scope.value

        history_since: None | str | Unset
        if isinstance(self.history_since, Unset):
            history_since = UNSET
        else:
            history_since = self.history_since

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "daily": daily,
                "days": days,
                "id": id,
                "limit_changes": limit_changes,
                "scope": scope,
            }
        )
        if history_since is not UNSET:
            field_dict["history_since"] = history_since

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quota_history_day import QuotaHistoryDay
        from ..models.quota_limit_change import QuotaLimitChange

        d = dict(src_dict)
        daily = []
        _daily = d.pop("daily")
        for daily_item_data in _daily:
            daily_item = QuotaHistoryDay.from_dict(daily_item_data)

            daily.append(daily_item)

        days = d.pop("days")

        id = d.pop("id")

        limit_changes = []
        _limit_changes = d.pop("limit_changes")
        for limit_changes_item_data in _limit_changes:
            limit_changes_item = QuotaLimitChange.from_dict(limit_changes_item_data)

            limit_changes.append(limit_changes_item)

        scope = QuotaHistoryScope(d.pop("scope"))

        def _parse_history_since(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        history_since = _parse_history_since(d.pop("history_since", UNSET))

        quota_history = cls(
            daily=daily,
            days=days,
            id=id,
            limit_changes=limit_changes,
            scope=scope,
            history_since=history_since,
        )

        quota_history.additional_properties = d
        return quota_history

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
