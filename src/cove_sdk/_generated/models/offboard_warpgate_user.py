from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.offboard_other_spelling import OffboardOtherSpelling
from ..models.offboard_warpgate_user_outcome import OffboardWarpgateUserOutcome
from ..types import UNSET, Unset

T = TypeVar("T", bound="OffboardWarpgateUser")


@_attrs_define
class OffboardWarpgateUser:
    """The person's Warpgate user, deleted last in the Warpgate step, and kept
    while tickets in their name remain on another Cove instance's targets
    (deleting it would delete those too). A user
    API token, password, one-time code or certificate of theirs signs in
    without the identity provider, and their roles reach every target; all
    of it goes with the user. If they sign in again through the identity
    provider, Warpgate provisions a new user for them.

        Attributes:
            outcome (OffboardWarpgateUserOutcome): What happened to the user's Warpgate user. The server sends only
                `deleted`, `not_found` or `failed`. It never sends `unknown`: that is how a
                client reads an outcome newer than itself, and it counts as a failure.
            error (None | str | Unset): Why finding or deleting the user failed, or why another spelling of
                the name was left alone, when `outcome` is `failed`. A Warpgate user
                whose name differs only in letter case may belong to another Cove
                user, or that could not be checked: it is then left untouched, and the
                run stays failed on every re-run while that holds. When the note says
                "their Warpgate user <id> was deleted" (a dry run: "would be
                deleted"), the user itself was deleted (or would be) and `failed` is
                only about the other spelling.
            id (None | str | Unset): Warpgate's id of the user, when Warpgate has one for them.
            other_spelling (None | OffboardOtherSpelling | Unset):
            own_outcome (None | OffboardWarpgateUserOutcome | Unset):
    """

    outcome: OffboardWarpgateUserOutcome
    error: None | str | Unset = UNSET
    id: None | str | Unset = UNSET
    other_spelling: None | OffboardOtherSpelling | Unset = UNSET
    own_outcome: None | OffboardWarpgateUserOutcome | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        outcome = self.outcome.value

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        other_spelling: None | str | Unset
        if isinstance(self.other_spelling, Unset):
            other_spelling = UNSET
        elif isinstance(self.other_spelling, OffboardOtherSpelling):
            other_spelling = self.other_spelling.value
        else:
            other_spelling = self.other_spelling

        own_outcome: None | str | Unset
        if isinstance(self.own_outcome, Unset):
            own_outcome = UNSET
        elif isinstance(self.own_outcome, OffboardWarpgateUserOutcome):
            own_outcome = self.own_outcome.value
        else:
            own_outcome = self.own_outcome

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outcome": outcome,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if id is not UNSET:
            field_dict["id"] = id
        if other_spelling is not UNSET:
            field_dict["other_spelling"] = other_spelling
        if own_outcome is not UNSET:
            field_dict["own_outcome"] = own_outcome

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        outcome = OffboardWarpgateUserOutcome(d.pop("outcome"))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_other_spelling(data: object) -> None | OffboardOtherSpelling | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                other_spelling_type_1 = OffboardOtherSpelling(data)

                return other_spelling_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OffboardOtherSpelling | Unset, data)

        other_spelling = _parse_other_spelling(d.pop("other_spelling", UNSET))

        def _parse_own_outcome(
            data: object,
        ) -> None | OffboardWarpgateUserOutcome | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                own_outcome_type_1 = OffboardWarpgateUserOutcome(data)

                return own_outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OffboardWarpgateUserOutcome | Unset, data)

        own_outcome = _parse_own_outcome(d.pop("own_outcome", UNSET))

        offboard_warpgate_user = cls(
            outcome=outcome,
            error=error,
            id=id,
            other_spelling=other_spelling,
            own_outcome=own_outcome,
        )

        offboard_warpgate_user.additional_properties = d
        return offboard_warpgate_user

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
