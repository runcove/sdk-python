from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="RaiseAttentionRequest")


@_attrs_define
class RaiseAttentionRequest:
    """Request body for `PUT /api/vms/{name}/attention`.

    Deliberately not `Debug`: a derived `Debug` would print the text into any
    log line that formats the request.

        Attributes:
            reason (str): One line, 1 to 200 characters and at most 800 bytes after trimming and
                NFC normalisation. A control character (a newline, tab or ESC
                included) or a Unicode format character (a bidi override or isolate, a
                zero-width character, the byte-order mark) is refused with 422 and
                nothing is stored. People read it as plain text.
    """

    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reason = d.pop("reason")

        raise_attention_request = cls(
            reason=reason,
        )

        raise_attention_request.additional_properties = d
        return raise_attention_request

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
