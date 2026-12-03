from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="TrustTestRequest")


@_attrs_define
class TrustTestRequest:
    """`POST /api/admin/trust/{name}/test` request body.

    Attributes:
        token (str): A job's identity token, as the job would present it.
    """

    token: str

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "token": token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        token = d.pop("token")

        trust_test_request = cls(
            token=token,
        )

        return trust_test_request
