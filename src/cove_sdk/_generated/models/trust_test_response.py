from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.trust_check_view import TrustCheckView


T = TypeVar("T", bound="TrustTestResponse")


@_attrs_define
class TrustTestResponse:
    """What `POST /api/admin/trust/{name}/test` answers.

    Attributes:
        checks (list[TrustCheckView]):
        matched (bool): Every check passed: the token would be exchanged, once.
        policy (str):
    """

    checks: list[TrustCheckView]
    matched: bool
    policy: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checks = []
        for checks_item_data in self.checks:
            checks_item = checks_item_data.to_dict()
            checks.append(checks_item)

        matched = self.matched

        policy = self.policy

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checks": checks,
                "matched": matched,
                "policy": policy,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.trust_check_view import TrustCheckView

        d = dict(src_dict)
        checks = []
        _checks = d.pop("checks")
        for checks_item_data in _checks:
            checks_item = TrustCheckView.from_dict(checks_item_data)

            checks.append(checks_item)

        matched = d.pop("matched")

        policy = d.pop("policy")

        trust_test_response = cls(
            checks=checks,
            matched=matched,
            policy=policy,
        )

        trust_test_response.additional_properties = d
        return trust_test_response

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
