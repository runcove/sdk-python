from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.vm_reach import VmReach
from ..models.vm_state import VmState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delete_after_stop_type_0 import DeleteAfterStopType0
    from ..models.delete_after_stop_type_1 import DeleteAfterStopType1
    from ..models.delete_after_stop_type_2 import DeleteAfterStopType2
    from ..models.vm_summary_tags import VmSummaryTags


T = TypeVar("T", bound="VmSummary")


@_attrs_define
class VmSummary:
    """GET /vms list item.

    Attributes:
        image (str):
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
        activity (None | str | Unset): What a VM in a steady stored state is doing right now. `"starting"`
            while a cold start is waiting for the guest agent, when `state` still
            reads `stopped`. Absent otherwise and from older daemons. Read-only
            label: it is not a `VmState` and never a state to wait for.
        created_at (None | str | Unset):
        created_by (None | str | Unset): Who made the VM, for a team-owned VM. Reserved as `origin` is;
            always absent for now.
        degraded (bool | Unset):
        degraded_reason (None | str | Unset):
        deletes_in_secs (int | None | Unset): Seconds until Cove deletes the VM because it is stopped, as the same
            field of `GET /api/vms/{name}/expiry` says; `null` when it is not
            stopped or is not deleted after a stop, when its server doesn't answer,
            and from older daemons. May go briefly negative before the deletion.
        expires_at (None | str | Unset): RFC 3339 time the VM expires. Reserved as `origin` is; always absent
            for now.
        ip_address (None | str | Unset):
        max_life_expires_in_secs (int | None | Unset): Seconds until the VM's maximum lifetime ends and Cove deletes it;
            `null` when it has none, when its server doesn't answer, and from older
            daemons. Also `null` while the VM is hibernated or failed: Cove doesn't
            delete it then. If its lifetime has ended, it is deleted soon after it
            wakes or is recovered.
        network_policy_needs_restart (bool | Unset): The VM's stored network policy needs a restart to take effect, as
            the same field in the VM's detail says. Sent only when
            true; absent from a Linux daemon and from older daemons, which read
            as false.
        on_stop (DeleteAfterStopType0 | DeleteAfterStopType1 | DeleteAfterStopType2 | None | Unset):
        origin (None | str | Unset): Where the VM came from (how it was made). Reserved for team-owned
            VMs, which fill it in a later release; always absent for now.
        owner (None | str | Unset): The VM's owner, when it is not the caller's: sent only by
            `GET /api/vms?include=team`, for a person's `team` VM (and, once the
            server sends `shared`, for a `shared` one). Absent otherwise and from
            older daemons.
        reach (None | Unset | VmReach):
        share_count (int | Unset): Number of active shares (grants) on this VM — user + team subjects.
            `0` when unshared or on legacy daemons; the owned-VM
            list row renders a "shared" badge when `> 0`. `#[serde(default)]` so
            older daemons deserialize cleanly.
        stopped_because (None | str | Unset): What a person should know about how the VM stopped, as one or more
            sentences
            to read: why Cove itself stopped it when nobody asked for the stop (for
            example, the program that serves the VM's disk failed), or that its power was
            cut before it had finished shutting down. Sent only for a stopped VM, and only
            when there is something to say; absent otherwise and from older servers.
        tags (VmSummaryTags | Unset): Tags on this VM. Absent on legacy daemons → empty map.
        team (None | str | Unset): The name of the team a VM of `?include=team` is attributed to, when the
            caller is a live member of it (`reach` is `team`, or `yours` for the
            caller's own VM so attributed). Absent otherwise and from older daemons.
        team_id (None | str | Unset): The id of the team named in `team`, stable where the name can change.
            Reserved: always absent for now, and from older daemons.
    """

    image: str
    name: str
    state: VmState
    activity: None | str | Unset = UNSET
    created_at: None | str | Unset = UNSET
    created_by: None | str | Unset = UNSET
    degraded: bool | Unset = UNSET
    degraded_reason: None | str | Unset = UNSET
    deletes_in_secs: int | None | Unset = UNSET
    expires_at: None | str | Unset = UNSET
    ip_address: None | str | Unset = UNSET
    max_life_expires_in_secs: int | None | Unset = UNSET
    network_policy_needs_restart: bool | Unset = UNSET
    on_stop: (
        DeleteAfterStopType0
        | DeleteAfterStopType1
        | DeleteAfterStopType2
        | None
        | Unset
    ) = UNSET
    origin: None | str | Unset = UNSET
    owner: None | str | Unset = UNSET
    reach: None | Unset | VmReach = UNSET
    share_count: int | Unset = UNSET
    stopped_because: None | str | Unset = UNSET
    tags: VmSummaryTags | Unset = UNSET
    team: None | str | Unset = UNSET
    team_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.delete_after_stop_type_0 import (
            DeleteAfterStopType0,
        )
        from ..models.delete_after_stop_type_1 import (
            DeleteAfterStopType1,
        )
        from ..models.delete_after_stop_type_2 import (
            DeleteAfterStopType2,
        )

        image = self.image

        name = self.name

        state = self.state.value

        activity: None | str | Unset
        if isinstance(self.activity, Unset):
            activity = UNSET
        else:
            activity = self.activity

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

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

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = self.expires_at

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

        network_policy_needs_restart = self.network_policy_needs_restart

        on_stop: dict[str, Any] | None | Unset
        if isinstance(self.on_stop, Unset):
            on_stop = UNSET
        elif (
            isinstance(self.on_stop, DeleteAfterStopType0)
            or isinstance(self.on_stop, DeleteAfterStopType1)
            or isinstance(self.on_stop, DeleteAfterStopType2)
        ):
            on_stop = self.on_stop.to_dict()
        else:
            on_stop = self.on_stop

        origin: None | str | Unset
        if isinstance(self.origin, Unset):
            origin = UNSET
        else:
            origin = self.origin

        owner: None | str | Unset
        if isinstance(self.owner, Unset):
            owner = UNSET
        else:
            owner = self.owner

        reach: None | str | Unset
        if isinstance(self.reach, Unset):
            reach = UNSET
        elif isinstance(self.reach, VmReach):
            reach = self.reach.value
        else:
            reach = self.reach

        share_count = self.share_count

        stopped_because: None | str | Unset
        if isinstance(self.stopped_because, Unset):
            stopped_because = UNSET
        else:
            stopped_because = self.stopped_because

        tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()

        team: None | str | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "image": image,
                "name": name,
                "state": state,
            }
        )
        if activity is not UNSET:
            field_dict["activity"] = activity
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if degraded is not UNSET:
            field_dict["degraded"] = degraded
        if degraded_reason is not UNSET:
            field_dict["degraded_reason"] = degraded_reason
        if deletes_in_secs is not UNSET:
            field_dict["deletes_in_secs"] = deletes_in_secs
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if max_life_expires_in_secs is not UNSET:
            field_dict["max_life_expires_in_secs"] = max_life_expires_in_secs
        if network_policy_needs_restart is not UNSET:
            field_dict["network_policy_needs_restart"] = network_policy_needs_restart
        if on_stop is not UNSET:
            field_dict["on_stop"] = on_stop
        if origin is not UNSET:
            field_dict["origin"] = origin
        if owner is not UNSET:
            field_dict["owner"] = owner
        if reach is not UNSET:
            field_dict["reach"] = reach
        if share_count is not UNSET:
            field_dict["share_count"] = share_count
        if stopped_because is not UNSET:
            field_dict["stopped_because"] = stopped_because
        if tags is not UNSET:
            field_dict["tags"] = tags
        if team is not UNSET:
            field_dict["team"] = team
        if team_id is not UNSET:
            field_dict["team_id"] = team_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.delete_after_stop_type_0 import (
            DeleteAfterStopType0,
        )
        from ..models.delete_after_stop_type_1 import (
            DeleteAfterStopType1,
        )
        from ..models.delete_after_stop_type_2 import (
            DeleteAfterStopType2,
        )
        from ..models.vm_summary_tags import VmSummaryTags

        d = dict(src_dict)
        image = d.pop("image")

        name = d.pop("name")

        state = VmState(d.pop("state"))

        def _parse_activity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        activity = _parse_activity(d.pop("activity", UNSET))

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("created_by", UNSET))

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

        def _parse_expires_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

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

        network_policy_needs_restart = d.pop("network_policy_needs_restart", UNSET)

        def _parse_on_stop(
            data: object,
        ) -> (
            DeleteAfterStopType0
            | DeleteAfterStopType1
            | DeleteAfterStopType2
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_delete_after_stop_type_0 = (
                    DeleteAfterStopType0.from_dict(data)
                )

                return componentsschemas_delete_after_stop_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_delete_after_stop_type_1 = (
                    DeleteAfterStopType1.from_dict(data)
                )

                return componentsschemas_delete_after_stop_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_delete_after_stop_type_2 = (
                    DeleteAfterStopType2.from_dict(data)
                )

                return componentsschemas_delete_after_stop_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                DeleteAfterStopType0
                | DeleteAfterStopType1
                | DeleteAfterStopType2
                | None
                | Unset,
                data,
            )

        on_stop = _parse_on_stop(d.pop("on_stop", UNSET))

        def _parse_origin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        origin = _parse_origin(d.pop("origin", UNSET))

        def _parse_owner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner = _parse_owner(d.pop("owner", UNSET))

        def _parse_reach(data: object) -> None | Unset | VmReach:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reach_type_1 = VmReach(data)

                return reach_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VmReach, data)

        reach = _parse_reach(d.pop("reach", UNSET))

        share_count = d.pop("share_count", UNSET)

        def _parse_stopped_because(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stopped_because = _parse_stopped_because(d.pop("stopped_because", UNSET))

        _tags = d.pop("tags", UNSET)
        tags: VmSummaryTags | Unset
        if isinstance(_tags, Unset):
            tags = UNSET
        else:
            tags = VmSummaryTags.from_dict(_tags)

        def _parse_team(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_team_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_id = _parse_team_id(d.pop("team_id", UNSET))

        vm_summary = cls(
            image=image,
            name=name,
            state=state,
            activity=activity,
            created_at=created_at,
            created_by=created_by,
            degraded=degraded,
            degraded_reason=degraded_reason,
            deletes_in_secs=deletes_in_secs,
            expires_at=expires_at,
            ip_address=ip_address,
            max_life_expires_in_secs=max_life_expires_in_secs,
            network_policy_needs_restart=network_policy_needs_restart,
            on_stop=on_stop,
            origin=origin,
            owner=owner,
            reach=reach,
            share_count=share_count,
            stopped_because=stopped_because,
            tags=tags,
            team=team,
            team_id=team_id,
        )

        vm_summary.additional_properties = d
        return vm_summary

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
