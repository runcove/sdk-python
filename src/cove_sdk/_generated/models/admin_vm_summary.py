from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.vm_state import VmState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ttl_policy import TtlPolicy


T = TypeVar("T", bound="AdminVmSummary")


@_attrs_define
class AdminVmSummary:
    """`GET /api/admin/vms[?user=]` list entry (the stale-VM view).
    `created_at` is the age anchor; `updated_at` is the last-activity
    fallback (touched on every state transition — start/stop/pause/resume/
    resize); `last_activity_at` is the durable last-activity
    signal, `None` until the idle detector's first Active observation. The
    stale-VM sort orders by `COALESCE(last_activity_at, updated_at)`.

    Published as `AdminVmSummary` (the `Dto` suffix is a Rust-side
    artifact). This is the copy that gets `ToSchema`: the handler serializes
    THIS type, converting from the identically-named `cove_service` value via
    `vm_to_wire` — see the NOTE on that duplicate.

        Attributes:
            created_at (str):
            image (str):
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
            vm_id (str):
            vm_name (str):
            degraded (bool | Unset):
            host (None | str | Unset): The host the VM is recorded on: `local` for the control host's own
                core, else the worker's name. Absent when the server does not name one
                (an older server, or a control host that holds no VMs of its own and
                has no name for its worker).
            last_activity_at (None | str | Unset):
            max_life_expires_in_secs (int | None | Unset): Seconds until the `max_lifetime_secs` cap expires; `None` if
                disabled,
                while the VM is hibernated or failed, and when its server doesn't answer.
                The same as in the VM's own detail.
            owner (None | str | Unset):
            ttl_policy (TtlPolicy | Unset): Per-VM TTL policy bundle. Both knobs default to "off" (`Never` / `None`);
                pool defaults and CLI flags merge into this on create.
    """

    created_at: str
    image: str
    state: VmState
    updated_at: str
    vm_id: str
    vm_name: str
    degraded: bool | Unset = UNSET
    host: None | str | Unset = UNSET
    last_activity_at: None | str | Unset = UNSET
    max_life_expires_in_secs: int | None | Unset = UNSET
    owner: None | str | Unset = UNSET
    ttl_policy: TtlPolicy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        image = self.image

        state = self.state.value

        updated_at = self.updated_at

        vm_id = self.vm_id

        vm_name = self.vm_name

        degraded = self.degraded

        host: None | str | Unset
        if isinstance(self.host, Unset):
            host = UNSET
        else:
            host = self.host

        last_activity_at: None | str | Unset
        if isinstance(self.last_activity_at, Unset):
            last_activity_at = UNSET
        else:
            last_activity_at = self.last_activity_at

        max_life_expires_in_secs: int | None | Unset
        if isinstance(self.max_life_expires_in_secs, Unset):
            max_life_expires_in_secs = UNSET
        else:
            max_life_expires_in_secs = self.max_life_expires_in_secs

        owner: None | str | Unset
        if isinstance(self.owner, Unset):
            owner = UNSET
        else:
            owner = self.owner

        ttl_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ttl_policy, Unset):
            ttl_policy = self.ttl_policy.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "image": image,
                "state": state,
                "updated_at": updated_at,
                "vm_id": vm_id,
                "vm_name": vm_name,
            }
        )
        if degraded is not UNSET:
            field_dict["degraded"] = degraded
        if host is not UNSET:
            field_dict["host"] = host
        if last_activity_at is not UNSET:
            field_dict["last_activity_at"] = last_activity_at
        if max_life_expires_in_secs is not UNSET:
            field_dict["max_life_expires_in_secs"] = max_life_expires_in_secs
        if owner is not UNSET:
            field_dict["owner"] = owner
        if ttl_policy is not UNSET:
            field_dict["ttl_policy"] = ttl_policy

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ttl_policy import TtlPolicy

        d = dict(src_dict)
        created_at = d.pop("created_at")

        image = d.pop("image")

        state = VmState(d.pop("state"))

        updated_at = d.pop("updated_at")

        vm_id = d.pop("vm_id")

        vm_name = d.pop("vm_name")

        degraded = d.pop("degraded", UNSET)

        def _parse_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        host = _parse_host(d.pop("host", UNSET))

        def _parse_last_activity_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_activity_at = _parse_last_activity_at(d.pop("last_activity_at", UNSET))

        def _parse_max_life_expires_in_secs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_life_expires_in_secs = _parse_max_life_expires_in_secs(
            d.pop("max_life_expires_in_secs", UNSET)
        )

        def _parse_owner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner = _parse_owner(d.pop("owner", UNSET))

        _ttl_policy = d.pop("ttl_policy", UNSET)
        ttl_policy: TtlPolicy | Unset
        if isinstance(_ttl_policy, Unset):
            ttl_policy = UNSET
        else:
            ttl_policy = TtlPolicy.from_dict(_ttl_policy)

        admin_vm_summary = cls(
            created_at=created_at,
            image=image,
            state=state,
            updated_at=updated_at,
            vm_id=vm_id,
            vm_name=vm_name,
            degraded=degraded,
            host=host,
            last_activity_at=last_activity_at,
            max_life_expires_in_secs=max_life_expires_in_secs,
            owner=owner,
            ttl_policy=ttl_policy,
        )

        admin_vm_summary.additional_properties = d
        return admin_vm_summary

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
