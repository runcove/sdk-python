from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="RotateWebhookSecretResponse")


@_attrs_define
class RotateWebhookSecretResponse:
    """Response of `POST /api/webhooks/{id}/rotate`
    (`handlers::webhooks::rotate_secret`). Not named in the outgoing
    hand-written spec (it was an inline object there) — named here per
    `crate::openapi`'s rule 3.

        Attributes:
            rotated_at (datetime.datetime):
            secret (str): The new `whsec_<64 hex>` signing secret. Shown exactly once — capture
                it now. During the configured grace window
                (`[webhooks] secret_rotation_grace_seconds`, default 24h) deliveries
                are dual-signed with both the old and new secret; after grace expires
                the old secret is dropped and only this one verifies.
            old_secret_until (datetime.datetime | None | Unset): Until when deliveries are signed with the old secret too:
                the same as
                `rotated_at` when the server has no grace window. Absent from an older
                server.
    """

    rotated_at: datetime.datetime
    secret: str
    old_secret_until: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rotated_at = self.rotated_at.isoformat()

        secret = self.secret

        old_secret_until: None | str | Unset
        if isinstance(self.old_secret_until, Unset):
            old_secret_until = UNSET
        elif isinstance(self.old_secret_until, datetime.datetime):
            old_secret_until = self.old_secret_until.isoformat()
        else:
            old_secret_until = self.old_secret_until

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rotated_at": rotated_at,
                "secret": secret,
            }
        )
        if old_secret_until is not UNSET:
            field_dict["old_secret_until"] = old_secret_until

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rotated_at = datetime.datetime.fromisoformat(d.pop("rotated_at"))

        secret = d.pop("secret")

        def _parse_old_secret_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                old_secret_until_type_0 = datetime.datetime.fromisoformat(data)

                return old_secret_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        old_secret_until = _parse_old_secret_until(d.pop("old_secret_until", UNSET))

        rotate_webhook_secret_response = cls(
            rotated_at=rotated_at,
            secret=secret,
            old_secret_until=old_secret_until,
        )

        rotate_webhook_secret_response.additional_properties = d
        return rotate_webhook_secret_response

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
