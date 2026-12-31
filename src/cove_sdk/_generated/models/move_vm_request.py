from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="MoveVmRequest")


@_attrs_define
class MoveVmRequest:
    """`POST /api/admin/vms/{name}/move` request body. An unknown field is
    refused, so a misspelt `dry_run` can never start the real move.

        Attributes:
            to (str): The host to move the VM to: a worker's `host_name`, or `local` for the
                control host.
            dry_run (bool | Unset): Report what the move would do and change nothing.
            hibernate (bool | Unset): The VM may run: it hibernates, moves and wakes on the new host, and its
                programs go on. It gets a new address. Without this only a stopped VM is
                moved. Send it with the dry run too, and again to go on with such a move.
            seen (None | str | Unset): The `seen` of the dry run whose list the person was shown. A start that
                ends something is refused without it, and when the list has changed
                since. Going on with a move that has started needs none.
            skip_unread_activity (bool | Unset): Go on when the old host's activity log cannot be read to its end. What
                that log still held about the VM and this server had not read, deletes
                included, is then lost for good. A log that can be read is read as
                ever, and a dry run ignores this.
    """

    to: str
    dry_run: bool | Unset = UNSET
    hibernate: bool | Unset = UNSET
    seen: None | str | Unset = UNSET
    skip_unread_activity: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        to = self.to

        dry_run = self.dry_run

        hibernate = self.hibernate

        seen: None | str | Unset
        if isinstance(self.seen, Unset):
            seen = UNSET
        else:
            seen = self.seen

        skip_unread_activity = self.skip_unread_activity

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "to": to,
            }
        )
        if dry_run is not UNSET:
            field_dict["dry_run"] = dry_run
        if hibernate is not UNSET:
            field_dict["hibernate"] = hibernate
        if seen is not UNSET:
            field_dict["seen"] = seen
        if skip_unread_activity is not UNSET:
            field_dict["skip_unread_activity"] = skip_unread_activity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        to = d.pop("to")

        dry_run = d.pop("dry_run", UNSET)

        hibernate = d.pop("hibernate", UNSET)

        def _parse_seen(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        seen = _parse_seen(d.pop("seen", UNSET))

        skip_unread_activity = d.pop("skip_unread_activity", UNSET)

        move_vm_request = cls(
            to=to,
            dry_run=dry_run,
            hibernate=hibernate,
            seen=seen,
            skip_unread_activity=skip_unread_activity,
        )

        return move_vm_request
