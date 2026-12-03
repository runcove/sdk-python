from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.trust_policy_view import TrustPolicyView


T = TypeVar("T", bound="TrustRemoveResponse")


@_attrs_define
class TrustRemoveResponse:
    """What `DELETE /api/admin/trust/{name}` answers.

    Attributes:
        ended_sign_ins (int): CI sign-ins that ended with the policy.
        policy (TrustPolicyView): A CI trust policy: which CI jobs may sign in, as which service identity,
            and with what. `GET /api/admin/trust` item and the policy in the other
            answers.
    """

    ended_sign_ins: int
    policy: TrustPolicyView
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ended_sign_ins = self.ended_sign_ins

        policy = self.policy.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ended_sign_ins": ended_sign_ins,
                "policy": policy,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.trust_policy_view import TrustPolicyView

        d = dict(src_dict)
        ended_sign_ins = d.pop("ended_sign_ins")

        policy = TrustPolicyView.from_dict(d.pop("policy"))

        trust_remove_response = cls(
            ended_sign_ins=ended_sign_ins,
            policy=policy,
        )

        trust_remove_response.additional_properties = d
        return trust_remove_response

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
