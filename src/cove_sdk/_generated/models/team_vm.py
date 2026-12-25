from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.vm_state import VmState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team_vm_tags import TeamVmTags


T = TypeVar("T", bound="TeamVm")


@_attrs_define
class TeamVm:
    """One VM in `GET /api/teams/{name}/vms` (the body is [`TeamVmPageDto`]).

    This is the shape that route returns for each VM, so it is a stable
    contract: a field is added, never renamed or retyped. Every key is always
    present; a value that does not apply is `null`, never omitted.

    A row for a VM still being created or already being deleted has no core
    record behind it, so `created_at`, `vcpus`, `memory_mb` and `disk_size_gb`
    are `null` for it and `image` is empty.

        Attributes:
            image (str):
            name (str):
            owner (str): Who owns the VM: a username, `team:<team>` for a VM made with the
                team's API key, or `svc:<name>` for one made with a service key.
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
            tags (TeamVmTags): The VM's tags; `{}` if none.
            team (str): The team the VM is attributed to.
            created_at (None | str | Unset): RFC 3339 time the VM was created (a pool VM: claimed).
            current_memory_mb (int | None | Unset): Memory in MiB the VM has now, as `current_memory_mb` of
                `GET /api/vms/{name}`: what the team's quota charges for it while it
                runs. `null` where `memory_mb` is, and from a server that predates the
                field.
            current_vcpus (int | None | Unset): vCPUs the VM has now, as `current_vcpus` of `GET /api/vms/{name}`:
                what the team's quota charges for it while it runs. `null` where
                `vcpus` is, and from a server that predates the field.
            disk_size_gb (int | None | Unset):
            last_active_at (None | str | Unset): RFC 3339 time of the VM's last recorded activity; `null` if none.
            max_lifetime_secs (int | None | Unset): Cap on the VM's life in seconds, counted from creation; `null` if none.
            memory_mb (int | None | Unset): Memory in MiB the VM boots with on a cold start, as `memory_mb` of
                `GET /api/vms/{name}`. After a live resize it is not what the VM has:
                `current_memory_mb` is.
            vcpus (int | None | Unset): vCPUs the VM boots with on a cold start, as `vcpus` of
                `GET /api/vms/{name}`. After a live resize it is not what the VM has:
                `current_vcpus` is.
    """

    image: str
    name: str
    owner: str
    state: VmState
    tags: TeamVmTags
    team: str
    created_at: None | str | Unset = UNSET
    current_memory_mb: int | None | Unset = UNSET
    current_vcpus: int | None | Unset = UNSET
    disk_size_gb: int | None | Unset = UNSET
    last_active_at: None | str | Unset = UNSET
    max_lifetime_secs: int | None | Unset = UNSET
    memory_mb: int | None | Unset = UNSET
    vcpus: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        image = self.image

        name = self.name

        owner = self.owner

        state = self.state.value

        tags = self.tags.to_dict()

        team = self.team

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        current_memory_mb: int | None | Unset
        if isinstance(self.current_memory_mb, Unset):
            current_memory_mb = UNSET
        else:
            current_memory_mb = self.current_memory_mb

        current_vcpus: int | None | Unset
        if isinstance(self.current_vcpus, Unset):
            current_vcpus = UNSET
        else:
            current_vcpus = self.current_vcpus

        disk_size_gb: int | None | Unset
        if isinstance(self.disk_size_gb, Unset):
            disk_size_gb = UNSET
        else:
            disk_size_gb = self.disk_size_gb

        last_active_at: None | str | Unset
        if isinstance(self.last_active_at, Unset):
            last_active_at = UNSET
        else:
            last_active_at = self.last_active_at

        max_lifetime_secs: int | None | Unset
        if isinstance(self.max_lifetime_secs, Unset):
            max_lifetime_secs = UNSET
        else:
            max_lifetime_secs = self.max_lifetime_secs

        memory_mb: int | None | Unset
        if isinstance(self.memory_mb, Unset):
            memory_mb = UNSET
        else:
            memory_mb = self.memory_mb

        vcpus: int | None | Unset
        if isinstance(self.vcpus, Unset):
            vcpus = UNSET
        else:
            vcpus = self.vcpus

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "image": image,
                "name": name,
                "owner": owner,
                "state": state,
                "tags": tags,
                "team": team,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if current_memory_mb is not UNSET:
            field_dict["current_memory_mb"] = current_memory_mb
        if current_vcpus is not UNSET:
            field_dict["current_vcpus"] = current_vcpus
        if disk_size_gb is not UNSET:
            field_dict["disk_size_gb"] = disk_size_gb
        if last_active_at is not UNSET:
            field_dict["last_active_at"] = last_active_at
        if max_lifetime_secs is not UNSET:
            field_dict["max_lifetime_secs"] = max_lifetime_secs
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb
        if vcpus is not UNSET:
            field_dict["vcpus"] = vcpus

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.team_vm_tags import TeamVmTags

        d = dict(src_dict)
        image = d.pop("image")

        name = d.pop("name")

        owner = d.pop("owner")

        state = VmState(d.pop("state"))

        tags = TeamVmTags.from_dict(d.pop("tags"))

        team = d.pop("team")

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_current_memory_mb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        current_memory_mb = _parse_current_memory_mb(d.pop("current_memory_mb", UNSET))

        def _parse_current_vcpus(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        current_vcpus = _parse_current_vcpus(d.pop("current_vcpus", UNSET))

        def _parse_disk_size_gb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        disk_size_gb = _parse_disk_size_gb(d.pop("disk_size_gb", UNSET))

        def _parse_last_active_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_active_at = _parse_last_active_at(d.pop("last_active_at", UNSET))

        def _parse_max_lifetime_secs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_lifetime_secs = _parse_max_lifetime_secs(d.pop("max_lifetime_secs", UNSET))

        def _parse_memory_mb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        memory_mb = _parse_memory_mb(d.pop("memory_mb", UNSET))

        def _parse_vcpus(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        vcpus = _parse_vcpus(d.pop("vcpus", UNSET))

        team_vm = cls(
            image=image,
            name=name,
            owner=owner,
            state=state,
            tags=tags,
            team=team,
            created_at=created_at,
            current_memory_mb=current_memory_mb,
            current_vcpus=current_vcpus,
            disk_size_gb=disk_size_gb,
            last_active_at=last_active_at,
            max_lifetime_secs=max_lifetime_secs,
            memory_mb=memory_mb,
            vcpus=vcpus,
        )

        team_vm.additional_properties = d
        return team_vm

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
