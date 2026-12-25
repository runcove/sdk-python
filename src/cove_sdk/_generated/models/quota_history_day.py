from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="QuotaHistoryDay")


@_attrs_define
class QuotaHistoryDay:
    """One quota's highest use on one UTC day, with each dimension's limit when its
    peak was first reached (a later change that day does not move it).

        Attributes:
            day (str): `YYYY-MM-DD`, UTC.
            disk_gb_limit (int):
            disk_gb_peak (int):
            ram_mb_limit (int):
            ram_mb_peak (int):
    """

    day: str
    disk_gb_limit: int
    disk_gb_peak: int
    ram_mb_limit: int
    ram_mb_peak: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        day = self.day

        disk_gb_limit = self.disk_gb_limit

        disk_gb_peak = self.disk_gb_peak

        ram_mb_limit = self.ram_mb_limit

        ram_mb_peak = self.ram_mb_peak

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "day": day,
                "disk_gb_limit": disk_gb_limit,
                "disk_gb_peak": disk_gb_peak,
                "ram_mb_limit": ram_mb_limit,
                "ram_mb_peak": ram_mb_peak,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        day = d.pop("day")

        disk_gb_limit = d.pop("disk_gb_limit")

        disk_gb_peak = d.pop("disk_gb_peak")

        ram_mb_limit = d.pop("ram_mb_limit")

        ram_mb_peak = d.pop("ram_mb_peak")

        quota_history_day = cls(
            day=day,
            disk_gb_limit=disk_gb_limit,
            disk_gb_peak=disk_gb_peak,
            ram_mb_limit=ram_mb_limit,
            ram_mb_peak=ram_mb_peak,
        )

        quota_history_day.additional_properties = d
        return quota_history_day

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
