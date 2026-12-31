from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.move_ends import MoveEnds
    from ..models.move_open_invites import MoveOpenInvites


T = TypeVar("T", bound="MoveVmResponse")


@_attrs_define
class MoveVmResponse:
    """`POST /api/admin/vms/{name}/move` response: a finished move or, in a dry
    run, what one would do.

        Attributes:
            dry_run (bool): True when nothing was moved and this is only what a move would do.
            from_ (str): The host the VM was on when its move began.
            to (str):
            vm_name (str):
            address (None | str | Unset): The VM's address on its new host. Absent in a dry run.
            ends (MoveEnds | None | Unset):
            open_invites (list[MoveOpenInvites] | None | Unset): The open invites on the VM's published ports, which the
                move ends.
                Only in a dry run; a port without one is left out.
            still_owed (None | str | Unset): What the old host still has to remove of the VM, as a sentence. The VM
                can be used meanwhile, but not moved again. Absent when nothing is left
                to remove, and in a dry run.
            stopped_after (None | str | Unset): The last step of an earlier run of this move, which stopped there.
                Only in a dry run, and absent when no move of the VM is open.
    """

    dry_run: bool
    from_: str
    to: str
    vm_name: str
    address: None | str | Unset = UNSET
    ends: MoveEnds | None | Unset = UNSET
    open_invites: list[MoveOpenInvites] | None | Unset = UNSET
    still_owed: None | str | Unset = UNSET
    stopped_after: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.move_ends import MoveEnds

        dry_run = self.dry_run

        from_ = self.from_

        to = self.to

        vm_name = self.vm_name

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        ends: dict[str, Any] | None | Unset
        if isinstance(self.ends, Unset):
            ends = UNSET
        elif isinstance(self.ends, MoveEnds):
            ends = self.ends.to_dict()
        else:
            ends = self.ends

        open_invites: list[dict[str, Any]] | None | Unset
        if isinstance(self.open_invites, Unset):
            open_invites = UNSET
        elif isinstance(self.open_invites, list):
            open_invites = []
            for open_invites_type_0_item_data in self.open_invites:
                open_invites_type_0_item = open_invites_type_0_item_data.to_dict()
                open_invites.append(open_invites_type_0_item)

        else:
            open_invites = self.open_invites

        still_owed: None | str | Unset
        if isinstance(self.still_owed, Unset):
            still_owed = UNSET
        else:
            still_owed = self.still_owed

        stopped_after: None | str | Unset
        if isinstance(self.stopped_after, Unset):
            stopped_after = UNSET
        else:
            stopped_after = self.stopped_after

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dry_run": dry_run,
                "from": from_,
                "to": to,
                "vm_name": vm_name,
            }
        )
        if address is not UNSET:
            field_dict["address"] = address
        if ends is not UNSET:
            field_dict["ends"] = ends
        if open_invites is not UNSET:
            field_dict["open_invites"] = open_invites
        if still_owed is not UNSET:
            field_dict["still_owed"] = still_owed
        if stopped_after is not UNSET:
            field_dict["stopped_after"] = stopped_after

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.move_ends import MoveEnds
        from ..models.move_open_invites import MoveOpenInvites

        d = dict(src_dict)
        dry_run = d.pop("dry_run")

        from_ = d.pop("from")

        to = d.pop("to")

        vm_name = d.pop("vm_name")

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_ends(data: object) -> MoveEnds | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ends_type_1 = MoveEnds.from_dict(data)

                return ends_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MoveEnds | None | Unset, data)

        ends = _parse_ends(d.pop("ends", UNSET))

        def _parse_open_invites(data: object) -> list[MoveOpenInvites] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                open_invites_type_0 = []
                _open_invites_type_0 = data
                for open_invites_type_0_item_data in _open_invites_type_0:
                    open_invites_type_0_item = MoveOpenInvites.from_dict(
                        open_invites_type_0_item_data
                    )

                    open_invites_type_0.append(open_invites_type_0_item)

                return open_invites_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MoveOpenInvites] | None | Unset, data)

        open_invites = _parse_open_invites(d.pop("open_invites", UNSET))

        def _parse_still_owed(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        still_owed = _parse_still_owed(d.pop("still_owed", UNSET))

        def _parse_stopped_after(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stopped_after = _parse_stopped_after(d.pop("stopped_after", UNSET))

        move_vm_response = cls(
            dry_run=dry_run,
            from_=from_,
            to=to,
            vm_name=vm_name,
            address=address,
            ends=ends,
            open_invites=open_invites,
            still_owed=still_owed,
            stopped_after=stopped_after,
        )

        move_vm_response.additional_properties = d
        return move_vm_response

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
