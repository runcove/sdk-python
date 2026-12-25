from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.disputed_name import DisputedName
    from ..models.drain_target import DrainTarget
    from ..models.drain_vm_dto import DrainVmDto


T = TypeVar("T", bound="AdminDrainResponse")


@_attrs_define
class AdminDrainResponse:
    """
    Attributes:
        attempted (int):
        attempted_vms (list[DrainVmDto]): Every VM the drain set out to stop, with the state it was in, whether or
            not its stop finished in time. `targets` reports a timed-out stop as `timed_out`; this
            list is the one to restart from. Sorted by name.
        budget_secs (int):
        failed (int):
        hibernated (list[DrainVmDto]): Hibernated VMs the drain found and left alone. Reported only.
        succeeded (int):
        targets (list[DrainTarget]):
        timed_out (int):
        disputed_names (list[DisputedName] | Unset): Names left out because two hosts claimed them and the record did
            not
            settle it: only that VM is missing from `targets` and was not stopped;
            the host's other VMs are in `targets` and were stopped. Omitted when no
            name was disputed.
        skipped_hosts (list[str] | Unset): Worker hosts left out because they did not answer: their VMs were not
            listed, so none is in `targets` and none was stopped. Omitted when every host answered.
    """

    attempted: int
    attempted_vms: list[DrainVmDto]
    budget_secs: int
    failed: int
    hibernated: list[DrainVmDto]
    succeeded: int
    targets: list[DrainTarget]
    timed_out: int
    disputed_names: list[DisputedName] | Unset = UNSET
    skipped_hosts: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attempted = self.attempted

        attempted_vms = []
        for attempted_vms_item_data in self.attempted_vms:
            attempted_vms_item = attempted_vms_item_data.to_dict()
            attempted_vms.append(attempted_vms_item)

        budget_secs = self.budget_secs

        failed = self.failed

        hibernated = []
        for hibernated_item_data in self.hibernated:
            hibernated_item = hibernated_item_data.to_dict()
            hibernated.append(hibernated_item)

        succeeded = self.succeeded

        targets = []
        for targets_item_data in self.targets:
            targets_item = targets_item_data.to_dict()
            targets.append(targets_item)

        timed_out = self.timed_out

        disputed_names: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.disputed_names, Unset):
            disputed_names = []
            for disputed_names_item_data in self.disputed_names:
                disputed_names_item = disputed_names_item_data.to_dict()
                disputed_names.append(disputed_names_item)

        skipped_hosts: list[str] | Unset = UNSET
        if not isinstance(self.skipped_hosts, Unset):
            skipped_hosts = self.skipped_hosts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attempted": attempted,
                "attempted_vms": attempted_vms,
                "budget_secs": budget_secs,
                "failed": failed,
                "hibernated": hibernated,
                "succeeded": succeeded,
                "targets": targets,
                "timed_out": timed_out,
            }
        )
        if disputed_names is not UNSET:
            field_dict["disputed_names"] = disputed_names
        if skipped_hosts is not UNSET:
            field_dict["skipped_hosts"] = skipped_hosts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.disputed_name import DisputedName
        from ..models.drain_target import DrainTarget
        from ..models.drain_vm_dto import DrainVmDto

        d = dict(src_dict)
        attempted = d.pop("attempted")

        attempted_vms = []
        _attempted_vms = d.pop("attempted_vms")
        for attempted_vms_item_data in _attempted_vms:
            attempted_vms_item = DrainVmDto.from_dict(attempted_vms_item_data)

            attempted_vms.append(attempted_vms_item)

        budget_secs = d.pop("budget_secs")

        failed = d.pop("failed")

        hibernated = []
        _hibernated = d.pop("hibernated")
        for hibernated_item_data in _hibernated:
            hibernated_item = DrainVmDto.from_dict(hibernated_item_data)

            hibernated.append(hibernated_item)

        succeeded = d.pop("succeeded")

        targets = []
        _targets = d.pop("targets")
        for targets_item_data in _targets:
            targets_item = DrainTarget.from_dict(targets_item_data)

            targets.append(targets_item)

        timed_out = d.pop("timed_out")

        _disputed_names = d.pop("disputed_names", UNSET)
        disputed_names: list[DisputedName] | Unset = UNSET
        if _disputed_names is not UNSET:
            disputed_names = []
            for disputed_names_item_data in _disputed_names:
                disputed_names_item = DisputedName.from_dict(disputed_names_item_data)

                disputed_names.append(disputed_names_item)

        skipped_hosts = cast(list[str], d.pop("skipped_hosts", UNSET))

        admin_drain_response = cls(
            attempted=attempted,
            attempted_vms=attempted_vms,
            budget_secs=budget_secs,
            failed=failed,
            hibernated=hibernated,
            succeeded=succeeded,
            targets=targets,
            timed_out=timed_out,
            disputed_names=disputed_names,
            skipped_hosts=skipped_hosts,
        )

        admin_drain_response.additional_properties = d
        return admin_drain_response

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
