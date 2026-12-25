from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quota_limits import QuotaLimits


T = TypeVar("T", bound="QuotaLimitChange")


@_attrs_define
class QuotaLimitChange:
    """One change to a quota's override.

    Attributes:
        changed_at (str): RFC 3339, UTC.
        new (QuotaLimits): A quota's override, `null` in a field meaning the host default applies.
        old (QuotaLimits): A quota's override, `null` in a field meaning the host default applies.
        changed_by (None | str | Unset): Who made the change (a username, or a key's kind and id), present only
            for an administrator and for the reader's own changes.
    """

    changed_at: str
    new: QuotaLimits
    old: QuotaLimits
    changed_by: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        changed_at = self.changed_at

        new = self.new.to_dict()

        old = self.old.to_dict()

        changed_by: None | str | Unset
        if isinstance(self.changed_by, Unset):
            changed_by = UNSET
        else:
            changed_by = self.changed_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "changed_at": changed_at,
                "new": new,
                "old": old,
            }
        )
        if changed_by is not UNSET:
            field_dict["changed_by"] = changed_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quota_limits import QuotaLimits

        d = dict(src_dict)
        changed_at = d.pop("changed_at")

        new = QuotaLimits.from_dict(d.pop("new"))

        old = QuotaLimits.from_dict(d.pop("old"))

        def _parse_changed_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        changed_by = _parse_changed_by(d.pop("changed_by", UNSET))

        quota_limit_change = cls(
            changed_at=changed_at,
            new=new,
            old=old,
            changed_by=changed_by,
        )

        quota_limit_change.additional_properties = d
        return quota_limit_change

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
