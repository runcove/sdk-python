from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="OpenVmMove")


@_attrs_define
class OpenVmMove:
    """One open move of a VM to another host, as `GET /api/admin/moves` lists it.

    Attributes:
        from_ (str): The host the VM was on when its move began.
        phase (str): The step the move is at: `checking`, `releasing`, `released`,
            `received`, `placed` or `pointed`.
        running (bool): Whether the move, or its cancelling, runs right now.
        since (str): When the move was started (RFC 3339, UTC).
        started_by (str): Who started it.
        to (str):
        vm_id (str):
        vm_name (str):
        last_error (None | str | Unset): Why the move stopped at this step. Absent when nothing has failed there.
        what_to_do (None | str | Unset): What an administrator can do about the move, as a sentence. Absent
            while a move that does not hibernate the VM runs.
    """

    from_: str
    phase: str
    running: bool
    since: str
    started_by: str
    to: str
    vm_id: str
    vm_name: str
    last_error: None | str | Unset = UNSET
    what_to_do: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        phase = self.phase

        running = self.running

        since = self.since

        started_by = self.started_by

        to = self.to

        vm_id = self.vm_id

        vm_name = self.vm_name

        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error

        what_to_do: None | str | Unset
        if isinstance(self.what_to_do, Unset):
            what_to_do = UNSET
        else:
            what_to_do = self.what_to_do

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from": from_,
                "phase": phase,
                "running": running,
                "since": since,
                "started_by": started_by,
                "to": to,
                "vm_id": vm_id,
                "vm_name": vm_name,
            }
        )
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if what_to_do is not UNSET:
            field_dict["what_to_do"] = what_to_do

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        from_ = d.pop("from")

        phase = d.pop("phase")

        running = d.pop("running")

        since = d.pop("since")

        started_by = d.pop("started_by")

        to = d.pop("to")

        vm_id = d.pop("vm_id")

        vm_name = d.pop("vm_name")

        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("last_error", UNSET))

        def _parse_what_to_do(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        what_to_do = _parse_what_to_do(d.pop("what_to_do", UNSET))

        open_vm_move = cls(
            from_=from_,
            phase=phase,
            running=running,
            since=since,
            started_by=started_by,
            to=to,
            vm_id=vm_id,
            vm_name=vm_name,
            last_error=last_error,
            what_to_do=what_to_do,
        )

        open_vm_move.additional_properties = d
        return open_vm_move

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
