from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.broadcast_lag_entry import BroadcastLagEntry
    from ..models.fleet_vm_range_entry import FleetVmRangeEntry
    from ..models.peer_guard_entry import PeerGuardEntry
    from ..models.request_refusal_entry import RequestRefusalEntry
    from ..models.snapshot_image_usage import SnapshotImageUsage
    from ..models.snapshot_reap_summary import SnapshotReapSummary
    from ..models.vm_address_check import VmAddressCheck


T = TypeVar("T", bound="AdminHostStateResponse")


@_attrs_define
class AdminHostStateResponse:
    """Admin host-page gauge body. Surfaces:
    * `ttl_pending_count` — VMs satisfying either TTL sweep predicate at
      query time (delete_after_stop grace expired or max_lifetime cap exceeded).
    * `audit_emit_failed_total` — process-lifetime count of best-effort
      audit INSERT failures. Sourced from the process-global counter in
      `cove_service::event_bus`. Useful for detecting persistent audit-log
      outages without a full Prometheus scrape.
    * `broadcast_lag` — per-(channel, consumer) process-lifetime totals of
      `Lagged(n)` events from the two daemon broadcast channels (`VmEvent`,
      `LifecycleEvent`). Sourced from `cove_server::broadcast_lag`. Lets an
      operator see which consumer is falling behind (and by how much) under
      multi-host fan-in without a Prometheus scrape.

      Attributes:
          audit_emit_failed_total (int):
          broadcast_lag (list[BroadcastLagEntry]): Per-(channel, consumer) broadcast-lag totals this process.
          orphaned_checkpoint_bytes (int): Total on-disk bytes for the orphaned checkpoints counted above
              (best-effort fs scan; same informational-gauge contract as
              `snapshot_images`).
          orphaned_checkpoint_count (int): Count of checkpoints (any state) whose source VM is gone
              (`checkpoints.vm_id IS NULL`) — the disk cost of the
              admin-checkpoint-reclamation gap this handler's sibling
              `GET /admin/checkpoints[?orphaned=true]` closes.
          snapshot_images (list[SnapshotImageUsage]): Per-image snapshot disk usage (version-dir count + bytes).
          ttl_pending_count (int):
          agent_hot_patch (bool | Unset): Whether this daemon can hot-patch guests with the embedded agent:
              false when the build embeds none or the daemon could not extract it
              at startup.
          connection_table_notices (list[str] | Unset): What an administrator should know about this host's table of
              connections,
              in whole sentences: the last sweep of the VMs' closed ones failed, or the
              table is too small for the VMs that are up. Empty while all is well. Not
              `required` in the schema: a daemon that predates it omits it.
          disk_numbers_kept (list[str] | None | Unset): The VMs whose old disk keeps its device number, by id. `None` for
              a key
              without `admin:vms:read`, as it names VMs. Not `required` in the schema:
              a daemon that predates it omits it.
          disk_numbers_unread (None | str | Unset): Why it cannot be told which VMs' old disks keep their number;
              `disk_numbers_kept` is `None` then. Not `required` in the schema: a daemon
              that predates it omits it.
          embedded_agent_version (None | str | Unset): Version of the guest agent this build embeds, or `None` when it
              embeds none. It stays set when the daemon could not extract the agent
              at startup (`agent_hot_patch` then says so). The admin Guest Agents
              page and the Overview's Out of date count compare each VM's reported
              version against it.
          fleet_vm_ranges (list[FleetVmRangeEntry] | Unset): What is wrong with the VM ranges of the hosts and their
              `[network] fleet_vm_block`. Empty when all is well, and where the setting
              is absent. Not `required` in the schema: a daemon that predates it omits
              it.
          key_presentations_ignored_total (int | Unset): Presentations to `POST /api/api-keys/revoke` this process
              answered
              that revoked nothing (not a key, no matching key, already revoked).
              They write no audit row, so this counter is where they show. Not
              `required` in the schema: a daemon that predates it omits it, and the
              generated SDKs must still decode that daemon's answer.
          peer_guard (None | PeerGuardEntry | Unset):
          request_refusals (list[RequestRefusalEntry] | Unset): Requests the external listener refused this process, per
              (route
              group, reason): an address its `allow`/`deny` lists refuse, or a
              spent per-address or per-credential budget. All twelve rows, zeros
              included. Not `required` in the schema: a daemon that predates it
              omits it.
          snapshot_last_reap (None | SnapshotReapSummary | Unset):
          vm_addresses (None | Unset | VmAddressCheck):
    """

    audit_emit_failed_total: int
    broadcast_lag: list[BroadcastLagEntry]
    orphaned_checkpoint_bytes: int
    orphaned_checkpoint_count: int
    snapshot_images: list[SnapshotImageUsage]
    ttl_pending_count: int
    agent_hot_patch: bool | Unset = UNSET
    connection_table_notices: list[str] | Unset = UNSET
    disk_numbers_kept: list[str] | None | Unset = UNSET
    disk_numbers_unread: None | str | Unset = UNSET
    embedded_agent_version: None | str | Unset = UNSET
    fleet_vm_ranges: list[FleetVmRangeEntry] | Unset = UNSET
    key_presentations_ignored_total: int | Unset = UNSET
    peer_guard: None | PeerGuardEntry | Unset = UNSET
    request_refusals: list[RequestRefusalEntry] | Unset = UNSET
    snapshot_last_reap: None | SnapshotReapSummary | Unset = UNSET
    vm_addresses: None | Unset | VmAddressCheck = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.peer_guard_entry import PeerGuardEntry
        from ..models.snapshot_reap_summary import SnapshotReapSummary
        from ..models.vm_address_check import VmAddressCheck

        audit_emit_failed_total = self.audit_emit_failed_total

        broadcast_lag = []
        for broadcast_lag_item_data in self.broadcast_lag:
            broadcast_lag_item = broadcast_lag_item_data.to_dict()
            broadcast_lag.append(broadcast_lag_item)

        orphaned_checkpoint_bytes = self.orphaned_checkpoint_bytes

        orphaned_checkpoint_count = self.orphaned_checkpoint_count

        snapshot_images = []
        for snapshot_images_item_data in self.snapshot_images:
            snapshot_images_item = snapshot_images_item_data.to_dict()
            snapshot_images.append(snapshot_images_item)

        ttl_pending_count = self.ttl_pending_count

        agent_hot_patch = self.agent_hot_patch

        connection_table_notices: list[str] | Unset = UNSET
        if not isinstance(self.connection_table_notices, Unset):
            connection_table_notices = self.connection_table_notices

        disk_numbers_kept: list[str] | None | Unset
        if isinstance(self.disk_numbers_kept, Unset):
            disk_numbers_kept = UNSET
        elif isinstance(self.disk_numbers_kept, list):
            disk_numbers_kept = self.disk_numbers_kept

        else:
            disk_numbers_kept = self.disk_numbers_kept

        disk_numbers_unread: None | str | Unset
        if isinstance(self.disk_numbers_unread, Unset):
            disk_numbers_unread = UNSET
        else:
            disk_numbers_unread = self.disk_numbers_unread

        embedded_agent_version: None | str | Unset
        if isinstance(self.embedded_agent_version, Unset):
            embedded_agent_version = UNSET
        else:
            embedded_agent_version = self.embedded_agent_version

        fleet_vm_ranges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fleet_vm_ranges, Unset):
            fleet_vm_ranges = []
            for fleet_vm_ranges_item_data in self.fleet_vm_ranges:
                fleet_vm_ranges_item = fleet_vm_ranges_item_data.to_dict()
                fleet_vm_ranges.append(fleet_vm_ranges_item)

        key_presentations_ignored_total = self.key_presentations_ignored_total

        peer_guard: dict[str, Any] | None | Unset
        if isinstance(self.peer_guard, Unset):
            peer_guard = UNSET
        elif isinstance(self.peer_guard, PeerGuardEntry):
            peer_guard = self.peer_guard.to_dict()
        else:
            peer_guard = self.peer_guard

        request_refusals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.request_refusals, Unset):
            request_refusals = []
            for request_refusals_item_data in self.request_refusals:
                request_refusals_item = request_refusals_item_data.to_dict()
                request_refusals.append(request_refusals_item)

        snapshot_last_reap: dict[str, Any] | None | Unset
        if isinstance(self.snapshot_last_reap, Unset):
            snapshot_last_reap = UNSET
        elif isinstance(self.snapshot_last_reap, SnapshotReapSummary):
            snapshot_last_reap = self.snapshot_last_reap.to_dict()
        else:
            snapshot_last_reap = self.snapshot_last_reap

        vm_addresses: dict[str, Any] | None | Unset
        if isinstance(self.vm_addresses, Unset):
            vm_addresses = UNSET
        elif isinstance(self.vm_addresses, VmAddressCheck):
            vm_addresses = self.vm_addresses.to_dict()
        else:
            vm_addresses = self.vm_addresses

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "audit_emit_failed_total": audit_emit_failed_total,
                "broadcast_lag": broadcast_lag,
                "orphaned_checkpoint_bytes": orphaned_checkpoint_bytes,
                "orphaned_checkpoint_count": orphaned_checkpoint_count,
                "snapshot_images": snapshot_images,
                "ttl_pending_count": ttl_pending_count,
            }
        )
        if agent_hot_patch is not UNSET:
            field_dict["agent_hot_patch"] = agent_hot_patch
        if connection_table_notices is not UNSET:
            field_dict["connection_table_notices"] = connection_table_notices
        if disk_numbers_kept is not UNSET:
            field_dict["disk_numbers_kept"] = disk_numbers_kept
        if disk_numbers_unread is not UNSET:
            field_dict["disk_numbers_unread"] = disk_numbers_unread
        if embedded_agent_version is not UNSET:
            field_dict["embedded_agent_version"] = embedded_agent_version
        if fleet_vm_ranges is not UNSET:
            field_dict["fleet_vm_ranges"] = fleet_vm_ranges
        if key_presentations_ignored_total is not UNSET:
            field_dict["key_presentations_ignored_total"] = (
                key_presentations_ignored_total
            )
        if peer_guard is not UNSET:
            field_dict["peer_guard"] = peer_guard
        if request_refusals is not UNSET:
            field_dict["request_refusals"] = request_refusals
        if snapshot_last_reap is not UNSET:
            field_dict["snapshot_last_reap"] = snapshot_last_reap
        if vm_addresses is not UNSET:
            field_dict["vm_addresses"] = vm_addresses

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.broadcast_lag_entry import BroadcastLagEntry
        from ..models.fleet_vm_range_entry import FleetVmRangeEntry
        from ..models.peer_guard_entry import PeerGuardEntry
        from ..models.request_refusal_entry import RequestRefusalEntry
        from ..models.snapshot_image_usage import SnapshotImageUsage
        from ..models.snapshot_reap_summary import SnapshotReapSummary
        from ..models.vm_address_check import VmAddressCheck

        d = dict(src_dict)
        audit_emit_failed_total = d.pop("audit_emit_failed_total")

        broadcast_lag = []
        _broadcast_lag = d.pop("broadcast_lag")
        for broadcast_lag_item_data in _broadcast_lag:
            broadcast_lag_item = BroadcastLagEntry.from_dict(broadcast_lag_item_data)

            broadcast_lag.append(broadcast_lag_item)

        orphaned_checkpoint_bytes = d.pop("orphaned_checkpoint_bytes")

        orphaned_checkpoint_count = d.pop("orphaned_checkpoint_count")

        snapshot_images = []
        _snapshot_images = d.pop("snapshot_images")
        for snapshot_images_item_data in _snapshot_images:
            snapshot_images_item = SnapshotImageUsage.from_dict(
                snapshot_images_item_data
            )

            snapshot_images.append(snapshot_images_item)

        ttl_pending_count = d.pop("ttl_pending_count")

        agent_hot_patch = d.pop("agent_hot_patch", UNSET)

        connection_table_notices = cast(
            list[str], d.pop("connection_table_notices", UNSET)
        )

        def _parse_disk_numbers_kept(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                disk_numbers_kept_type_0 = cast(list[str], data)

                return disk_numbers_kept_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        disk_numbers_kept = _parse_disk_numbers_kept(d.pop("disk_numbers_kept", UNSET))

        def _parse_disk_numbers_unread(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        disk_numbers_unread = _parse_disk_numbers_unread(
            d.pop("disk_numbers_unread", UNSET)
        )

        def _parse_embedded_agent_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        embedded_agent_version = _parse_embedded_agent_version(
            d.pop("embedded_agent_version", UNSET)
        )

        _fleet_vm_ranges = d.pop("fleet_vm_ranges", UNSET)
        fleet_vm_ranges: list[FleetVmRangeEntry] | Unset = UNSET
        if _fleet_vm_ranges is not UNSET:
            fleet_vm_ranges = []
            for fleet_vm_ranges_item_data in _fleet_vm_ranges:
                fleet_vm_ranges_item = FleetVmRangeEntry.from_dict(
                    fleet_vm_ranges_item_data
                )

                fleet_vm_ranges.append(fleet_vm_ranges_item)

        key_presentations_ignored_total = d.pop(
            "key_presentations_ignored_total", UNSET
        )

        def _parse_peer_guard(data: object) -> None | PeerGuardEntry | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                peer_guard_type_1 = PeerGuardEntry.from_dict(data)

                return peer_guard_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeerGuardEntry | Unset, data)

        peer_guard = _parse_peer_guard(d.pop("peer_guard", UNSET))

        _request_refusals = d.pop("request_refusals", UNSET)
        request_refusals: list[RequestRefusalEntry] | Unset = UNSET
        if _request_refusals is not UNSET:
            request_refusals = []
            for request_refusals_item_data in _request_refusals:
                request_refusals_item = RequestRefusalEntry.from_dict(
                    request_refusals_item_data
                )

                request_refusals.append(request_refusals_item)

        def _parse_snapshot_last_reap(
            data: object,
        ) -> None | SnapshotReapSummary | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                snapshot_last_reap_type_1 = SnapshotReapSummary.from_dict(data)

                return snapshot_last_reap_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SnapshotReapSummary | Unset, data)

        snapshot_last_reap = _parse_snapshot_last_reap(
            d.pop("snapshot_last_reap", UNSET)
        )

        def _parse_vm_addresses(data: object) -> None | Unset | VmAddressCheck:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                vm_addresses_type_1 = VmAddressCheck.from_dict(data)

                return vm_addresses_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VmAddressCheck, data)

        vm_addresses = _parse_vm_addresses(d.pop("vm_addresses", UNSET))

        admin_host_state_response = cls(
            audit_emit_failed_total=audit_emit_failed_total,
            broadcast_lag=broadcast_lag,
            orphaned_checkpoint_bytes=orphaned_checkpoint_bytes,
            orphaned_checkpoint_count=orphaned_checkpoint_count,
            snapshot_images=snapshot_images,
            ttl_pending_count=ttl_pending_count,
            agent_hot_patch=agent_hot_patch,
            connection_table_notices=connection_table_notices,
            disk_numbers_kept=disk_numbers_kept,
            disk_numbers_unread=disk_numbers_unread,
            embedded_agent_version=embedded_agent_version,
            fleet_vm_ranges=fleet_vm_ranges,
            key_presentations_ignored_total=key_presentations_ignored_total,
            peer_guard=peer_guard,
            request_refusals=request_refusals,
            snapshot_last_reap=snapshot_last_reap,
            vm_addresses=vm_addresses,
        )

        admin_host_state_response.additional_properties = d
        return admin_host_state_response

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
