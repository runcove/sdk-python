from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.desktop_control import DesktopControl
from ..models.desktop_failure import DesktopFailure
from ..models.desktop_state import DesktopState
from ..types import UNSET, Unset

T = TypeVar("T", bound="VmDesktop")


@_attrs_define
class VmDesktop:
    """`GET` and `PUT /vms/{name}/desktop` response body.

    Attributes:
        control (DesktopControl): Who holds the desktop's keyboard and mouse.
        needs_a_person (bool): Whether the VM has raised its "needs a person" signal
            (`/vms/{name}/attention`); the signal's text is not carried here.
        state (DesktopState): Where a VM's desktop stands.
        control_since (datetime.datetime | None | Unset): When `control` took its present value (RFC 3339); absent while
            `control` is `none`.
        failure (DesktopFailure | None | Unset):
        link (None | str | Unset): The VM's own address, which opens the desktop for whoever may open the
            VM's address; present only while `state` is `on`.
        needs_a_person_since (datetime.datetime | None | Unset): When that signal was first raised (RFC 3339); absent
            while
            `needs_a_person` is false.
    """

    control: DesktopControl
    needs_a_person: bool
    state: DesktopState
    control_since: datetime.datetime | None | Unset = UNSET
    failure: DesktopFailure | None | Unset = UNSET
    link: None | str | Unset = UNSET
    needs_a_person_since: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        control = self.control.value

        needs_a_person = self.needs_a_person

        state = self.state.value

        control_since: None | str | Unset
        if isinstance(self.control_since, Unset):
            control_since = UNSET
        elif isinstance(self.control_since, datetime.datetime):
            control_since = self.control_since.isoformat()
        else:
            control_since = self.control_since

        failure: None | str | Unset
        if isinstance(self.failure, Unset):
            failure = UNSET
        elif isinstance(self.failure, DesktopFailure):
            failure = self.failure.value
        else:
            failure = self.failure

        link: None | str | Unset
        if isinstance(self.link, Unset):
            link = UNSET
        else:
            link = self.link

        needs_a_person_since: None | str | Unset
        if isinstance(self.needs_a_person_since, Unset):
            needs_a_person_since = UNSET
        elif isinstance(self.needs_a_person_since, datetime.datetime):
            needs_a_person_since = self.needs_a_person_since.isoformat()
        else:
            needs_a_person_since = self.needs_a_person_since

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "control": control,
                "needs_a_person": needs_a_person,
                "state": state,
            }
        )
        if control_since is not UNSET:
            field_dict["control_since"] = control_since
        if failure is not UNSET:
            field_dict["failure"] = failure
        if link is not UNSET:
            field_dict["link"] = link
        if needs_a_person_since is not UNSET:
            field_dict["needs_a_person_since"] = needs_a_person_since

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        control = DesktopControl(d.pop("control"))

        needs_a_person = d.pop("needs_a_person")

        state = DesktopState(d.pop("state"))

        def _parse_control_since(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                control_since_type_0 = datetime.datetime.fromisoformat(data)

                return control_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        control_since = _parse_control_since(d.pop("control_since", UNSET))

        def _parse_failure(data: object) -> DesktopFailure | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failure_type_1 = DesktopFailure(data)

                return failure_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DesktopFailure | None | Unset, data)

        failure = _parse_failure(d.pop("failure", UNSET))

        def _parse_link(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        link = _parse_link(d.pop("link", UNSET))

        def _parse_needs_a_person_since(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                needs_a_person_since_type_0 = datetime.datetime.fromisoformat(data)

                return needs_a_person_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        needs_a_person_since = _parse_needs_a_person_since(
            d.pop("needs_a_person_since", UNSET)
        )

        vm_desktop = cls(
            control=control,
            needs_a_person=needs_a_person,
            state=state,
            control_since=control_since,
            failure=failure,
            link=link,
            needs_a_person_since=needs_a_person_since,
        )

        vm_desktop.additional_properties = d
        return vm_desktop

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
