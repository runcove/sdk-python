from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trust_policy_view import TrustPolicyView


T = TypeVar("T", bound="TrustAddResponse")


@_attrs_define
class TrustAddResponse:
    """What `PUT /api/admin/trust/{name}` answers.

    Attributes:
        ended_sign_ins (int): CI sign-ins that ended with the replaced policy.
        policy (TrustPolicyView): A CI trust policy: which CI jobs may sign in, as which service identity,
            and with what. `GET /api/admin/trust` item and the policy in the other
            answers.
        replaced (None | TrustPolicyView | Unset):
    """

    ended_sign_ins: int
    policy: TrustPolicyView
    replaced: None | TrustPolicyView | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.trust_policy_view import TrustPolicyView

        ended_sign_ins = self.ended_sign_ins

        policy = self.policy.to_dict()

        replaced: dict[str, Any] | None | Unset
        if isinstance(self.replaced, Unset):
            replaced = UNSET
        elif isinstance(self.replaced, TrustPolicyView):
            replaced = self.replaced.to_dict()
        else:
            replaced = self.replaced

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ended_sign_ins": ended_sign_ins,
                "policy": policy,
            }
        )
        if replaced is not UNSET:
            field_dict["replaced"] = replaced

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.trust_policy_view import TrustPolicyView

        d = dict(src_dict)
        ended_sign_ins = d.pop("ended_sign_ins")

        policy = TrustPolicyView.from_dict(d.pop("policy"))

        def _parse_replaced(data: object) -> None | TrustPolicyView | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                replaced_type_1 = TrustPolicyView.from_dict(data)

                return replaced_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TrustPolicyView | Unset, data)

        replaced = _parse_replaced(d.pop("replaced", UNSET))

        trust_add_response = cls(
            ended_sign_ins=ended_sign_ins,
            policy=policy,
            replaced=replaced,
        )

        trust_add_response.additional_properties = d
        return trust_add_response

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
