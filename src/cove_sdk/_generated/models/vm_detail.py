from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.disk_format import DiskFormat
from ..models.vm_state import VmState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.auto_pause_policy_type_0 import AutoPausePolicyType0
    from ..models.auto_pause_policy_type_1 import AutoPausePolicyType1
    from ..models.ttl_policy import TtlPolicy
    from ..models.vm_detail_tags import VmDetailTags


T = TypeVar("T", bound="VmDetail")


@_attrs_define
class VmDetail:
    """GET /vms/{name} response body.

    The elastic-envelope fields (`vcpus_min/max`, `memory_min/max_mb`,
    `current_vcpus`, `current_memory_mb`) and the TTL fields are all
    `#[serde(default)]` so legacy daemons that don't emit them deserialize
    cleanly.

        Attributes:
            auto_pause_policy (AutoPausePolicyType0 | AutoPausePolicyType1): What Cove does with a VM that has gone idle.

                `AutoPause` pauses the VM after `idle_timeout_secs` without traffic:
                scheduling stops, memory stays resident, and the VM resumes instantly on
                the next packet. `AlwaysOn` leaves it running.
            created_at (str):
            disk_size_gb (int):
            image (str):
            mac_address (str):
            memory_mb (int): Memory in MiB the VM boots with on a cold start. Not what the VM has
                now: after a resize, for a clone of a VM that was resized, or when the
                VM was made ready ahead of time and resized up to the size asked for
                as it was handed over (a create asking 4096 can show `memory_mb` 2048
                and `current_memory_mb` 4096), `current_memory_mb` is the memory the
                guest holds. A stop and a start boots at `memory_mb` and then grows
                the VM back to `current_memory_mb`.
            name (str):
            state (VmState): VM lifecycle state as reported by the Cove REST API and persisted by core.

                Serializes to lowercase JSON strings (`"running"`, `"hibernated"`, …). The
                one exception is `ForceStopping`, which spells its wire value
                `"force_stopping"` — see the variant's own note.

                # One authoritative spelling per state

                [`VmState::as_wire_str`] is the single place a state's wire name is
                written down. `Display`, [`std::str::FromStr`] and every SQL predicate that
                filters the `vms.state` column are all derived from it (via
                [`VmState::ALL`]), so renaming a state is a compile error at each derived
                site rather than a silent behaviour change. Hand-maintained copies let a
                query filter on a spelling no schema version holds, or a badge go
                unstyled for a state it does not know.

                The serde encoding is the one representation still declared separately
                (attributes cannot call a function); `unit_vm_state_wire_roundtrip` pins the
                two against each other for every variant.

                # What a person is shown is a separate concern

                [`VmState::display_name`] carries the words for a human — `"Force
                stopping"`, not the wire value `force_stopping`. Presentation layers must
                use it verbatim rather than capitalising the wire string, which would show
                `force_stopping` as `Force_stopping`.

                # Retired names are rejected

                The states are `hibernating`, `hibernated`, `waking` and
                `force_stopping`; the spellings `suspending`, `suspended`, `restoring` and
                `forcekilling` are **rejected** on the way in, by serde and by `FromStr`
                alike. Migration 035 rewrites every stored row, so the retired spellings
                exist nowhere after it runs and nothing has to be read in two spellings.
            updated_at (str):
            vcpus (int): vCPUs the VM boots with on a cold start. Not what it has now: after a
                resize, or when the VM was made ready ahead of time and resized up to
                the size asked for as it was handed over, `current_vcpus` is what it
                has. A stop and a start boots at `vcpus` and then grows the VM back to
                `current_vcpus`.
            vm_id (str):
            activity (None | str | Unset): What a VM in a steady stored state is doing right now. `"starting"`
                while a cold start is waiting for the guest agent, when `state` still
                reads `stopped`. Absent otherwise and from older daemons. Read-only
                label: it is not a `VmState` and never a state to wait for.
            agent_capabilities (list[str] | Unset): Capability tokens from the last handshake (`vms.capabilities`).
            agent_handshake_at (None | str | Unset): RFC 3339 time of the last completed agent handshake
                (`vms.agent_handshake_at`). Absent before the first one, and from a
                daemon that predates the field.
            agent_protocol_version (int | None | Unset): Agent wire-protocol version from the handshake
                (`vms.agent_protocol_version`,
                migration 012). `#[serde(default)]` so legacy daemons that omit it
                deserialize cleanly as `None`.
            agent_stale (bool | Unset): The last handshake reported a protocol below the host's
                (`vms.agent_stale`); the reconciler pushes a fresh agent.
            agent_version (None | str | Unset):
            current_memory_mb (int | Unset): Memory in MiB the VM has now: what `free` inside the guest reports
                as its total, give or take what the kernel keeps for itself. Quota is
                charged on this.
            current_vcpus (int | Unset): vCPUs the VM has now. Quota is charged on this.
            datapath (None | str | Unset): How a VM on a Mac reaches the network: `"relay"`, which keeps it
                apart from other VMs and from the Mac's own services (except the
                TCP ports in `[local_network] host_ports`), or `"vmnet"`, which does
                not. Present only for a running or paused VM on a Mac.
            degraded (bool | Unset):
            degraded_reason (None | str | Unset):
            deletes_in_secs (int | None | Unset):
            disk_format (DiskFormat | Unset):
            fetching_disk_bytes (int | None | Unset): While the VM is starting and its disk is not on its server yet: about
                how many bytes that start fetches first. Absent otherwise, when the
                server does not know, and from older servers.
            host (None | str | Unset): The host the VM is recorded on: `local` for the control host's own
                core, else the worker's name. Only an administrator's read carries it,
                and that of an account the server's administrator has listed in `[auth]
                choose_host_users`; absent for every other caller and from older
                daemons.
            ip_address (None | str | Unset):
            max_life_expires_in_secs (int | None | Unset): Seconds until the `max_lifetime_secs` cap expires; `None` if
                disabled, and
                while the VM is hibernated or failed: Cove doesn't delete it then. If the
                cap has passed, Cove refuses to wake or recover it until the cap is raised or removed.
            membership_only_permissions (list[str] | Unset): The entries of `permissions` the caller holds only because they
                are a
                member of the team the VM belongs to: a member may stop, start, pause
                and resume a teammate's VM (`vm.power`), but a route that changes how
                the VM runs, such as its auto-pause policy, needs the permission held
                as the owner, an administrator or through a grant, and refuses these.
                Empty for everyone else, and absent from a server that predates the
                field. Plain strings, read as `permissions` is.
            memory_max_mb (int | Unset): Most memory in MiB a resize can give the VM while it runs.
            memory_min_mb (int | Unset): Least memory in MiB a resize can take the VM down to.
            network_policy_needs_restart (bool | Unset): Whether this VM must be restarted before its stored network policy
                takes effect: it is under an allowlist its Mac helper does not hold or
                does not say it holds, or the stored policy could not be read. Restart
                the VM, then set the policy again. Present only for a running or paused
                VM on a Mac that needs it.
            network_policy_warnings (list[str] | Unset): What the VM's user should know about its network, one plain
                sentence
                each. On a Mac, what the stored network policy holds that is never in
                force: under an allowlist, a rule naming port 53 or 853 opens nothing,
                because those ports are refused to every address. On Linux, that the VM
                has as many connections open as a VM may have, or opens new ones faster
                than it may. On either, what cove does with port 80 where the VM's desktop
                uses it. Present only when there is something to say.
            permissions (list[str] | Unset): What the caller may do to this VM: owner and administrator hold every
                permission, a share or team grant holds its role's. The web UI shows
                an action only when this lists its permission (`vm.power` for
                hibernate and wake, `vm.snapshot` for clone and checkpoint). An API
                key's scopes can narrow what it may call further. Absent from a server
                that predates the field.

                Plain strings, not a closed set: an owner holds every permission, so
                a permission a newer server adds reaches every owner's client. Skip a
                name you do not know rather than fail to read the VM.
            stopped_because (None | str | Unset): What a person should know about how the VM stopped, as one or more
                sentences
                to read: why Cove itself stopped it when nobody asked for the stop (for
                example, the program that serves the VM's disk failed), or that its power was
                cut before it had finished shutting down. Sent only for a stopped VM, and only
                when there is something to say; absent otherwise and from older servers.
            tags (VmDetailTags | Unset):
            ttl_policy (TtlPolicy | Unset): Per-VM TTL policy bundle. Both knobs default to "off" (`Never` / `None`);
                pool defaults and CLI flags merge into this on create.
            vcpus_max (int | Unset): Most vCPUs a resize can give the VM while it runs.
            vcpus_min (int | Unset): Fewest vCPUs a resize can take the VM down to.
    """

    auto_pause_policy: AutoPausePolicyType0 | AutoPausePolicyType1
    created_at: str
    disk_size_gb: int
    image: str
    mac_address: str
    memory_mb: int
    name: str
    state: VmState
    updated_at: str
    vcpus: int
    vm_id: str
    activity: None | str | Unset = UNSET
    agent_capabilities: list[str] | Unset = UNSET
    agent_handshake_at: None | str | Unset = UNSET
    agent_protocol_version: int | None | Unset = UNSET
    agent_stale: bool | Unset = UNSET
    agent_version: None | str | Unset = UNSET
    current_memory_mb: int | Unset = UNSET
    current_vcpus: int | Unset = UNSET
    datapath: None | str | Unset = UNSET
    degraded: bool | Unset = UNSET
    degraded_reason: None | str | Unset = UNSET
    deletes_in_secs: int | None | Unset = UNSET
    disk_format: DiskFormat | Unset = UNSET
    fetching_disk_bytes: int | None | Unset = UNSET
    host: None | str | Unset = UNSET
    ip_address: None | str | Unset = UNSET
    max_life_expires_in_secs: int | None | Unset = UNSET
    membership_only_permissions: list[str] | Unset = UNSET
    memory_max_mb: int | Unset = UNSET
    memory_min_mb: int | Unset = UNSET
    network_policy_needs_restart: bool | Unset = UNSET
    network_policy_warnings: list[str] | Unset = UNSET
    permissions: list[str] | Unset = UNSET
    stopped_because: None | str | Unset = UNSET
    tags: VmDetailTags | Unset = UNSET
    ttl_policy: TtlPolicy | Unset = UNSET
    vcpus_max: int | Unset = UNSET
    vcpus_min: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.auto_pause_policy_type_0 import (
            AutoPausePolicyType0,
        )

        auto_pause_policy: dict[str, Any]
        if isinstance(self.auto_pause_policy, AutoPausePolicyType0):
            auto_pause_policy = self.auto_pause_policy.to_dict()
        else:
            auto_pause_policy = self.auto_pause_policy.to_dict()

        created_at = self.created_at

        disk_size_gb = self.disk_size_gb

        image = self.image

        mac_address = self.mac_address

        memory_mb = self.memory_mb

        name = self.name

        state = self.state.value

        updated_at = self.updated_at

        vcpus = self.vcpus

        vm_id = self.vm_id

        activity: None | str | Unset
        if isinstance(self.activity, Unset):
            activity = UNSET
        else:
            activity = self.activity

        agent_capabilities: list[str] | Unset = UNSET
        if not isinstance(self.agent_capabilities, Unset):
            agent_capabilities = self.agent_capabilities

        agent_handshake_at: None | str | Unset
        if isinstance(self.agent_handshake_at, Unset):
            agent_handshake_at = UNSET
        else:
            agent_handshake_at = self.agent_handshake_at

        agent_protocol_version: int | None | Unset
        if isinstance(self.agent_protocol_version, Unset):
            agent_protocol_version = UNSET
        else:
            agent_protocol_version = self.agent_protocol_version

        agent_stale = self.agent_stale

        agent_version: None | str | Unset
        if isinstance(self.agent_version, Unset):
            agent_version = UNSET
        else:
            agent_version = self.agent_version

        current_memory_mb = self.current_memory_mb

        current_vcpus = self.current_vcpus

        datapath: None | str | Unset
        if isinstance(self.datapath, Unset):
            datapath = UNSET
        else:
            datapath = self.datapath

        degraded = self.degraded

        degraded_reason: None | str | Unset
        if isinstance(self.degraded_reason, Unset):
            degraded_reason = UNSET
        else:
            degraded_reason = self.degraded_reason

        deletes_in_secs: int | None | Unset
        if isinstance(self.deletes_in_secs, Unset):
            deletes_in_secs = UNSET
        else:
            deletes_in_secs = self.deletes_in_secs

        disk_format: str | Unset = UNSET
        if not isinstance(self.disk_format, Unset):
            disk_format = self.disk_format.value

        fetching_disk_bytes: int | None | Unset
        if isinstance(self.fetching_disk_bytes, Unset):
            fetching_disk_bytes = UNSET
        else:
            fetching_disk_bytes = self.fetching_disk_bytes

        host: None | str | Unset
        if isinstance(self.host, Unset):
            host = UNSET
        else:
            host = self.host

        ip_address: None | str | Unset
        if isinstance(self.ip_address, Unset):
            ip_address = UNSET
        else:
            ip_address = self.ip_address

        max_life_expires_in_secs: int | None | Unset
        if isinstance(self.max_life_expires_in_secs, Unset):
            max_life_expires_in_secs = UNSET
        else:
            max_life_expires_in_secs = self.max_life_expires_in_secs

        membership_only_permissions: list[str] | Unset = UNSET
        if not isinstance(self.membership_only_permissions, Unset):
            membership_only_permissions = self.membership_only_permissions

        memory_max_mb = self.memory_max_mb

        memory_min_mb = self.memory_min_mb

        network_policy_needs_restart = self.network_policy_needs_restart

        network_policy_warnings: list[str] | Unset = UNSET
        if not isinstance(self.network_policy_warnings, Unset):
            network_policy_warnings = self.network_policy_warnings

        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions

        stopped_because: None | str | Unset
        if isinstance(self.stopped_because, Unset):
            stopped_because = UNSET
        else:
            stopped_because = self.stopped_because

        tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()

        ttl_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ttl_policy, Unset):
            ttl_policy = self.ttl_policy.to_dict()

        vcpus_max = self.vcpus_max

        vcpus_min = self.vcpus_min

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "auto_pause_policy": auto_pause_policy,
                "created_at": created_at,
                "disk_size_gb": disk_size_gb,
                "image": image,
                "mac_address": mac_address,
                "memory_mb": memory_mb,
                "name": name,
                "state": state,
                "updated_at": updated_at,
                "vcpus": vcpus,
                "vm_id": vm_id,
            }
        )
        if activity is not UNSET:
            field_dict["activity"] = activity
        if agent_capabilities is not UNSET:
            field_dict["agent_capabilities"] = agent_capabilities
        if agent_handshake_at is not UNSET:
            field_dict["agent_handshake_at"] = agent_handshake_at
        if agent_protocol_version is not UNSET:
            field_dict["agent_protocol_version"] = agent_protocol_version
        if agent_stale is not UNSET:
            field_dict["agent_stale"] = agent_stale
        if agent_version is not UNSET:
            field_dict["agent_version"] = agent_version
        if current_memory_mb is not UNSET:
            field_dict["current_memory_mb"] = current_memory_mb
        if current_vcpus is not UNSET:
            field_dict["current_vcpus"] = current_vcpus
        if datapath is not UNSET:
            field_dict["datapath"] = datapath
        if degraded is not UNSET:
            field_dict["degraded"] = degraded
        if degraded_reason is not UNSET:
            field_dict["degraded_reason"] = degraded_reason
        if deletes_in_secs is not UNSET:
            field_dict["deletes_in_secs"] = deletes_in_secs
        if disk_format is not UNSET:
            field_dict["disk_format"] = disk_format
        if fetching_disk_bytes is not UNSET:
            field_dict["fetching_disk_bytes"] = fetching_disk_bytes
        if host is not UNSET:
            field_dict["host"] = host
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if max_life_expires_in_secs is not UNSET:
            field_dict["max_life_expires_in_secs"] = max_life_expires_in_secs
        if membership_only_permissions is not UNSET:
            field_dict["membership_only_permissions"] = membership_only_permissions
        if memory_max_mb is not UNSET:
            field_dict["memory_max_mb"] = memory_max_mb
        if memory_min_mb is not UNSET:
            field_dict["memory_min_mb"] = memory_min_mb
        if network_policy_needs_restart is not UNSET:
            field_dict["network_policy_needs_restart"] = network_policy_needs_restart
        if network_policy_warnings is not UNSET:
            field_dict["network_policy_warnings"] = network_policy_warnings
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if stopped_because is not UNSET:
            field_dict["stopped_because"] = stopped_because
        if tags is not UNSET:
            field_dict["tags"] = tags
        if ttl_policy is not UNSET:
            field_dict["ttl_policy"] = ttl_policy
        if vcpus_max is not UNSET:
            field_dict["vcpus_max"] = vcpus_max
        if vcpus_min is not UNSET:
            field_dict["vcpus_min"] = vcpus_min

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.auto_pause_policy_type_0 import (
            AutoPausePolicyType0,
        )
        from ..models.auto_pause_policy_type_1 import (
            AutoPausePolicyType1,
        )
        from ..models.ttl_policy import TtlPolicy
        from ..models.vm_detail_tags import VmDetailTags

        d = dict(src_dict)

        def _parse_auto_pause_policy(
            data: object,
        ) -> AutoPausePolicyType0 | AutoPausePolicyType1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_auto_pause_policy_type_0 = (
                    AutoPausePolicyType0.from_dict(data)
                )

                return componentsschemas_auto_pause_policy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_auto_pause_policy_type_1 = AutoPausePolicyType1.from_dict(
                data
            )

            return componentsschemas_auto_pause_policy_type_1

        auto_pause_policy = _parse_auto_pause_policy(d.pop("auto_pause_policy"))

        created_at = d.pop("created_at")

        disk_size_gb = d.pop("disk_size_gb")

        image = d.pop("image")

        mac_address = d.pop("mac_address")

        memory_mb = d.pop("memory_mb")

        name = d.pop("name")

        state = VmState(d.pop("state"))

        updated_at = d.pop("updated_at")

        vcpus = d.pop("vcpus")

        vm_id = d.pop("vm_id")

        def _parse_activity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        activity = _parse_activity(d.pop("activity", UNSET))

        agent_capabilities = cast(list[str], d.pop("agent_capabilities", UNSET))

        def _parse_agent_handshake_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent_handshake_at = _parse_agent_handshake_at(
            d.pop("agent_handshake_at", UNSET)
        )

        def _parse_agent_protocol_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        agent_protocol_version = _parse_agent_protocol_version(
            d.pop("agent_protocol_version", UNSET)
        )

        agent_stale = d.pop("agent_stale", UNSET)

        def _parse_agent_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent_version = _parse_agent_version(d.pop("agent_version", UNSET))

        current_memory_mb = d.pop("current_memory_mb", UNSET)

        current_vcpus = d.pop("current_vcpus", UNSET)

        def _parse_datapath(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        datapath = _parse_datapath(d.pop("datapath", UNSET))

        degraded = d.pop("degraded", UNSET)

        def _parse_degraded_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        degraded_reason = _parse_degraded_reason(d.pop("degraded_reason", UNSET))

        def _parse_deletes_in_secs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        deletes_in_secs = _parse_deletes_in_secs(d.pop("deletes_in_secs", UNSET))

        _disk_format = d.pop("disk_format", UNSET)
        disk_format: DiskFormat | Unset
        if isinstance(_disk_format, Unset):
            disk_format = UNSET
        else:
            disk_format = DiskFormat(_disk_format)

        def _parse_fetching_disk_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fetching_disk_bytes = _parse_fetching_disk_bytes(
            d.pop("fetching_disk_bytes", UNSET)
        )

        def _parse_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        host = _parse_host(d.pop("host", UNSET))

        def _parse_ip_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip_address = _parse_ip_address(d.pop("ip_address", UNSET))

        def _parse_max_life_expires_in_secs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_life_expires_in_secs = _parse_max_life_expires_in_secs(
            d.pop("max_life_expires_in_secs", UNSET)
        )

        membership_only_permissions = cast(
            list[str], d.pop("membership_only_permissions", UNSET)
        )

        memory_max_mb = d.pop("memory_max_mb", UNSET)

        memory_min_mb = d.pop("memory_min_mb", UNSET)

        network_policy_needs_restart = d.pop("network_policy_needs_restart", UNSET)

        network_policy_warnings = cast(
            list[str], d.pop("network_policy_warnings", UNSET)
        )

        permissions = cast(list[str], d.pop("permissions", UNSET))

        def _parse_stopped_because(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stopped_because = _parse_stopped_because(d.pop("stopped_because", UNSET))

        _tags = d.pop("tags", UNSET)
        tags: VmDetailTags | Unset
        if isinstance(_tags, Unset):
            tags = UNSET
        else:
            tags = VmDetailTags.from_dict(_tags)

        _ttl_policy = d.pop("ttl_policy", UNSET)
        ttl_policy: TtlPolicy | Unset
        if isinstance(_ttl_policy, Unset):
            ttl_policy = UNSET
        else:
            ttl_policy = TtlPolicy.from_dict(_ttl_policy)

        vcpus_max = d.pop("vcpus_max", UNSET)

        vcpus_min = d.pop("vcpus_min", UNSET)

        vm_detail = cls(
            auto_pause_policy=auto_pause_policy,
            created_at=created_at,
            disk_size_gb=disk_size_gb,
            image=image,
            mac_address=mac_address,
            memory_mb=memory_mb,
            name=name,
            state=state,
            updated_at=updated_at,
            vcpus=vcpus,
            vm_id=vm_id,
            activity=activity,
            agent_capabilities=agent_capabilities,
            agent_handshake_at=agent_handshake_at,
            agent_protocol_version=agent_protocol_version,
            agent_stale=agent_stale,
            agent_version=agent_version,
            current_memory_mb=current_memory_mb,
            current_vcpus=current_vcpus,
            datapath=datapath,
            degraded=degraded,
            degraded_reason=degraded_reason,
            deletes_in_secs=deletes_in_secs,
            disk_format=disk_format,
            fetching_disk_bytes=fetching_disk_bytes,
            host=host,
            ip_address=ip_address,
            max_life_expires_in_secs=max_life_expires_in_secs,
            membership_only_permissions=membership_only_permissions,
            memory_max_mb=memory_max_mb,
            memory_min_mb=memory_min_mb,
            network_policy_needs_restart=network_policy_needs_restart,
            network_policy_warnings=network_policy_warnings,
            permissions=permissions,
            stopped_because=stopped_because,
            tags=tags,
            ttl_policy=ttl_policy,
            vcpus_max=vcpus_max,
            vcpus_min=vcpus_min,
        )

        vm_detail.additional_properties = d
        return vm_detail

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
