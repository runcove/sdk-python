from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.build_info import BuildInfo
    from ..models.traffic_monitor_status import TrafficMonitorStatus
    from ..models.unknown_port_drop import UnknownPortDrop


T = TypeVar("T", bound="HealthResponse")


@_attrs_define
class HealthResponse:
    """
    Attributes:
        pool_available (int):
        status (str):
        uptime_secs (int):
        vms_running (int):
        api_version (int | Unset):
        build_info (BuildInfo | None | Unset):
        connection_limit_off (None | str | Unset): Set, saying so, while this daemon's limit of open connections per VM
            (`[network] max_connections_per_vm`) is not in force; the daemon's log
            says why. Its VMs run all the same, and `status` stays `ok`. Absent
            otherwise, and from servers that predate the field.
        disk_numbers_kept (int | None | Unset): How many VMs' old disks keep their device number, because cove's root
            step
            could not finish giving them back. It tries again by itself; the log of its `cove-blk-free@` service says why.
            `status` stays `ok`. Absent when there is none, and from servers that
            predate the field.
        egress_enforcing (bool | None | Unset): `true` while this daemon's config asks for egress enforcement
            (`[network.egress] enforce`), which is in progress and for a test host
            only. Absent when it does not, and from servers that predate the field.
        egress_unenforced (None | str | Unset): Set while this daemon's egress table cannot enforce restricted
            policies because a bridge netfilter switch (such as
            `net.bridge.bridge-nf-call-iptables`) is not 1, naming the switch.
            New restricted policies are refused while it is set, and VMs already
            restricted are not enforced. `status` stays `ok`. Absent otherwise,
            and from servers that predate the field.
        instance (None | str | Unset): The `[daemon] instance_label` this daemon was configured with: set only
            on a test instance, so test tooling can refuse destructive or upgrade
            runs anywhere else. Absent from the body when not configured
            (production), and from servers that predate the field.
        min_cli_version (str | Unset):
        oci_refused (None | str | Unset): Set while this daemon refuses every OCI image reference because it
            could not build its registry client, saying so and why. `status`
            stays `ok`: its VMs and golden images still work. Absent otherwise, and
            from servers that predate the field.
        own_memory_swap (None | str | Unset): Set while cove's own memory can be swapped out, some of it is in swap
            already, or cove cannot tell. Says which, and the step that fixes it. A
            VM that runs in cove's own group is named here too: cove's memory is
            still kept out of swap then, but that VM gives back less memory when it
            is paused. `status` stays `ok`. Absent otherwise, on a Mac, and from
            servers that predate the field.
        server_version (str | Unset):
        traffic_monitor (None | TrafficMonitorStatus | Unset):
        unknown_port_drop (None | UnknownPortDrop | Unset):
        wake_jump (bool | None | Unset): `true` while this daemon's wake jump is active: Warpgate then sends a
            plain `ssh` to a hibernated VM through the jump, which waits while the
            VM wakes. Absent when the jump is off or not (yet) registered, and from
            servers that predate the field.
    """

    pool_available: int
    status: str
    uptime_secs: int
    vms_running: int
    api_version: int | Unset = UNSET
    build_info: BuildInfo | None | Unset = UNSET
    connection_limit_off: None | str | Unset = UNSET
    disk_numbers_kept: int | None | Unset = UNSET
    egress_enforcing: bool | None | Unset = UNSET
    egress_unenforced: None | str | Unset = UNSET
    instance: None | str | Unset = UNSET
    min_cli_version: str | Unset = UNSET
    oci_refused: None | str | Unset = UNSET
    own_memory_swap: None | str | Unset = UNSET
    server_version: str | Unset = UNSET
    traffic_monitor: None | TrafficMonitorStatus | Unset = UNSET
    unknown_port_drop: None | UnknownPortDrop | Unset = UNSET
    wake_jump: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.build_info import BuildInfo
        from ..models.traffic_monitor_status import (
            TrafficMonitorStatus,
        )
        from ..models.unknown_port_drop import UnknownPortDrop

        pool_available = self.pool_available

        status = self.status

        uptime_secs = self.uptime_secs

        vms_running = self.vms_running

        api_version = self.api_version

        build_info: dict[str, Any] | None | Unset
        if isinstance(self.build_info, Unset):
            build_info = UNSET
        elif isinstance(self.build_info, BuildInfo):
            build_info = self.build_info.to_dict()
        else:
            build_info = self.build_info

        connection_limit_off: None | str | Unset
        if isinstance(self.connection_limit_off, Unset):
            connection_limit_off = UNSET
        else:
            connection_limit_off = self.connection_limit_off

        disk_numbers_kept: int | None | Unset
        if isinstance(self.disk_numbers_kept, Unset):
            disk_numbers_kept = UNSET
        else:
            disk_numbers_kept = self.disk_numbers_kept

        egress_enforcing: bool | None | Unset
        if isinstance(self.egress_enforcing, Unset):
            egress_enforcing = UNSET
        else:
            egress_enforcing = self.egress_enforcing

        egress_unenforced: None | str | Unset
        if isinstance(self.egress_unenforced, Unset):
            egress_unenforced = UNSET
        else:
            egress_unenforced = self.egress_unenforced

        instance: None | str | Unset
        if isinstance(self.instance, Unset):
            instance = UNSET
        else:
            instance = self.instance

        min_cli_version = self.min_cli_version

        oci_refused: None | str | Unset
        if isinstance(self.oci_refused, Unset):
            oci_refused = UNSET
        else:
            oci_refused = self.oci_refused

        own_memory_swap: None | str | Unset
        if isinstance(self.own_memory_swap, Unset):
            own_memory_swap = UNSET
        else:
            own_memory_swap = self.own_memory_swap

        server_version = self.server_version

        traffic_monitor: dict[str, Any] | None | Unset
        if isinstance(self.traffic_monitor, Unset):
            traffic_monitor = UNSET
        elif isinstance(self.traffic_monitor, TrafficMonitorStatus):
            traffic_monitor = self.traffic_monitor.to_dict()
        else:
            traffic_monitor = self.traffic_monitor

        unknown_port_drop: dict[str, Any] | None | Unset
        if isinstance(self.unknown_port_drop, Unset):
            unknown_port_drop = UNSET
        elif isinstance(self.unknown_port_drop, UnknownPortDrop):
            unknown_port_drop = self.unknown_port_drop.to_dict()
        else:
            unknown_port_drop = self.unknown_port_drop

        wake_jump: bool | None | Unset
        if isinstance(self.wake_jump, Unset):
            wake_jump = UNSET
        else:
            wake_jump = self.wake_jump

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pool_available": pool_available,
                "status": status,
                "uptime_secs": uptime_secs,
                "vms_running": vms_running,
            }
        )
        if api_version is not UNSET:
            field_dict["api_version"] = api_version
        if build_info is not UNSET:
            field_dict["build_info"] = build_info
        if connection_limit_off is not UNSET:
            field_dict["connection_limit_off"] = connection_limit_off
        if disk_numbers_kept is not UNSET:
            field_dict["disk_numbers_kept"] = disk_numbers_kept
        if egress_enforcing is not UNSET:
            field_dict["egress_enforcing"] = egress_enforcing
        if egress_unenforced is not UNSET:
            field_dict["egress_unenforced"] = egress_unenforced
        if instance is not UNSET:
            field_dict["instance"] = instance
        if min_cli_version is not UNSET:
            field_dict["min_cli_version"] = min_cli_version
        if oci_refused is not UNSET:
            field_dict["oci_refused"] = oci_refused
        if own_memory_swap is not UNSET:
            field_dict["own_memory_swap"] = own_memory_swap
        if server_version is not UNSET:
            field_dict["server_version"] = server_version
        if traffic_monitor is not UNSET:
            field_dict["traffic_monitor"] = traffic_monitor
        if unknown_port_drop is not UNSET:
            field_dict["unknown_port_drop"] = unknown_port_drop
        if wake_jump is not UNSET:
            field_dict["wake_jump"] = wake_jump

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.build_info import BuildInfo
        from ..models.traffic_monitor_status import (
            TrafficMonitorStatus,
        )
        from ..models.unknown_port_drop import UnknownPortDrop

        d = dict(src_dict)
        pool_available = d.pop("pool_available")

        status = d.pop("status")

        uptime_secs = d.pop("uptime_secs")

        vms_running = d.pop("vms_running")

        api_version = d.pop("api_version", UNSET)

        def _parse_build_info(data: object) -> BuildInfo | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                build_info_type_1 = BuildInfo.from_dict(data)

                return build_info_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BuildInfo | None | Unset, data)

        build_info = _parse_build_info(d.pop("build_info", UNSET))

        def _parse_connection_limit_off(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connection_limit_off = _parse_connection_limit_off(
            d.pop("connection_limit_off", UNSET)
        )

        def _parse_disk_numbers_kept(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        disk_numbers_kept = _parse_disk_numbers_kept(d.pop("disk_numbers_kept", UNSET))

        def _parse_egress_enforcing(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        egress_enforcing = _parse_egress_enforcing(d.pop("egress_enforcing", UNSET))

        def _parse_egress_unenforced(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        egress_unenforced = _parse_egress_unenforced(d.pop("egress_unenforced", UNSET))

        def _parse_instance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instance = _parse_instance(d.pop("instance", UNSET))

        min_cli_version = d.pop("min_cli_version", UNSET)

        def _parse_oci_refused(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        oci_refused = _parse_oci_refused(d.pop("oci_refused", UNSET))

        def _parse_own_memory_swap(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        own_memory_swap = _parse_own_memory_swap(d.pop("own_memory_swap", UNSET))

        server_version = d.pop("server_version", UNSET)

        def _parse_traffic_monitor(data: object) -> None | TrafficMonitorStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                traffic_monitor_type_1 = TrafficMonitorStatus.from_dict(data)

                return traffic_monitor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TrafficMonitorStatus | Unset, data)

        traffic_monitor = _parse_traffic_monitor(d.pop("traffic_monitor", UNSET))

        def _parse_unknown_port_drop(data: object) -> None | UnknownPortDrop | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unknown_port_drop_type_1 = UnknownPortDrop.from_dict(data)

                return unknown_port_drop_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UnknownPortDrop | Unset, data)

        unknown_port_drop = _parse_unknown_port_drop(d.pop("unknown_port_drop", UNSET))

        def _parse_wake_jump(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        wake_jump = _parse_wake_jump(d.pop("wake_jump", UNSET))

        health_response = cls(
            pool_available=pool_available,
            status=status,
            uptime_secs=uptime_secs,
            vms_running=vms_running,
            api_version=api_version,
            build_info=build_info,
            connection_limit_off=connection_limit_off,
            disk_numbers_kept=disk_numbers_kept,
            egress_enforcing=egress_enforcing,
            egress_unenforced=egress_unenforced,
            instance=instance,
            min_cli_version=min_cli_version,
            oci_refused=oci_refused,
            own_memory_swap=own_memory_swap,
            server_version=server_version,
            traffic_monitor=traffic_monitor,
            unknown_port_drop=unknown_port_drop,
            wake_jump=wake_jump,
        )

        health_response.additional_properties = d
        return health_response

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
