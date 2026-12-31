from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.old_sign_in import OldSignIn


T = TypeVar("T", bound="OldSignIns")


@_attrs_define
class OldSignIns:
    """The CLI sign-ins made on the old login-code page that are still valid.
    They all end a day after the server first ran without that page.

        Attributes:
            ends_at (str): When the last of them ends (RFC 3339, UTC).
            still_valid (int): How many are still valid and end then, or earlier by themselves.
            cannot_end (list[OldSignIn] | Unset): Those the server cannot end by itself, because an early version did
                not record their gateway ticket. The person's own sign-out everywhere
                (`POST /api/me/signins/revoke-all`) ends one. So does an administrator's
                `POST /api/admin/users/{username}/revoke-sessions`, which also ends the
                person's connected apps and the service keys bound to them.
            overdue (bool | Unset): They should have ended over an hour ago: the gateway does not delete
                them. The server tries again every 5 minutes.
    """

    ends_at: str
    still_valid: int
    cannot_end: list[OldSignIn] | Unset = UNSET
    overdue: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ends_at = self.ends_at

        still_valid = self.still_valid

        cannot_end: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cannot_end, Unset):
            cannot_end = []
            for cannot_end_item_data in self.cannot_end:
                cannot_end_item = cannot_end_item_data.to_dict()
                cannot_end.append(cannot_end_item)

        overdue = self.overdue

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ends_at": ends_at,
                "still_valid": still_valid,
            }
        )
        if cannot_end is not UNSET:
            field_dict["cannot_end"] = cannot_end
        if overdue is not UNSET:
            field_dict["overdue"] = overdue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.old_sign_in import OldSignIn

        d = dict(src_dict)
        ends_at = d.pop("ends_at")

        still_valid = d.pop("still_valid")

        _cannot_end = d.pop("cannot_end", UNSET)
        cannot_end: list[OldSignIn] | Unset = UNSET
        if _cannot_end is not UNSET:
            cannot_end = []
            for cannot_end_item_data in _cannot_end:
                cannot_end_item = OldSignIn.from_dict(cannot_end_item_data)

                cannot_end.append(cannot_end_item)

        overdue = d.pop("overdue", UNSET)

        old_sign_ins = cls(
            ends_at=ends_at,
            still_valid=still_valid,
            cannot_end=cannot_end,
            overdue=overdue,
        )

        old_sign_ins.additional_properties = d
        return old_sign_ins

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
