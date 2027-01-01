from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.vm_state import VmState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delete_after_stop_type_0 import DeleteAfterStopType0
    from ..models.delete_after_stop_type_1 import DeleteAfterStopType1
    from ..models.delete_after_stop_type_2 import DeleteAfterStopType2


T = TypeVar("T", bound="SharedVmSummary")


@_attrs_define
class SharedVmSummary:
    """GET /vms/shared-with-me response body.

    A DIFFERENT shape from [`VmSummaryDto`] on purpose, not an oversight: the
    handler (`handlers::shares::get_shared_with_me`) projects the service-side
    `UserVmInfo` directly and never enriches with tags or the share count —
    this is a lighter list endpoint (see the handler's own doc comment). It
    adds `owner` (absent from `VmSummaryDto`, since your own VMs have no
    "owner" distinct from you) and omits `created_at`/`tags`/`share_count`.

    Named here rather than left inline; the outgoing hand-written
    `sdk/openapi.yaml` has no `/vms/shared-with-me` entry at all, so there is
    no earlier schema name to keep.

    Every client-side `list_shared_vms` decodes THIS type. Decoding
    `VmSummaryDto` instead parses cleanly (serde tolerates unknown fields)
    while dropping `owner`, so `cove ls --shared-with-me` would render no
    sharer at all. If you add a client impl, decode this shape.

        Attributes:
            image (str):
            name (str):
            owner (str): Owner username — always populated for this endpoint (every row here
                is, by definition, a VM the caller does not own).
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
            degraded (bool | Unset):
            degraded_reason (None | str | Unset):
            deletes_in_secs (int | None | Unset): Seconds until Cove deletes the VM because it is stopped, as the same
                field of `GET /api/vms/{name}/expiry` says; `null` when it is not
                stopped or is not deleted after a stop, when its server doesn't answer,
                and from older daemons. May go briefly negative before the deletion.
            ip_address (None | str | Unset):
            max_life_expires_in_secs (int | None | Unset): Seconds until the VM's maximum lifetime ends and Cove deletes it;
                `null` when it has none, when its server doesn't answer, and from older
                daemons. Also `null` while the VM is hibernated or failed: Cove doesn't
                delete it then. If its lifetime has ended, it is deleted soon after it
                wakes or is recovered.
            on_stop (DeleteAfterStopType0 | DeleteAfterStopType1 | DeleteAfterStopType2 | None | Unset):
            stopped_because (None | str | Unset): What a person should know about how the VM stopped, as one or more
                sentences
                to read: why Cove itself stopped it when nobody asked for the stop (for
                example, the program that serves the VM's disk failed), or that its power was
                cut before it had finished shutting down. Sent only for a stopped VM, and only
                when there is something to say; absent otherwise and from older servers.
    """

    image: str
    name: str
    owner: str
    state: VmState
    degraded: bool | Unset = UNSET
    degraded_reason: None | str | Unset = UNSET
    deletes_in_secs: int | None | Unset = UNSET
    ip_address: None | str | Unset = UNSET
    max_life_expires_in_secs: int | None | Unset = UNSET
    on_stop: (
        DeleteAfterStopType0
        | DeleteAfterStopType1
        | DeleteAfterStopType2
        | None
        | Unset
    ) = UNSET
    stopped_because: None | str | Unset = UNSET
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

        owner = self.owner

        state = self.state.value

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

        stopped_because: None | str | Unset
        if isinstance(self.stopped_because, Unset):
            stopped_because = UNSET
        else:
            stopped_because = self.stopped_because

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "image": image,
                "name": name,
                "owner": owner,
                "state": state,
            }
        )
        if degraded is not UNSET:
            field_dict["degraded"] = degraded
        if degraded_reason is not UNSET:
            field_dict["degraded_reason"] = degraded_reason
        if deletes_in_secs is not UNSET:
            field_dict["deletes_in_secs"] = deletes_in_secs
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if max_life_expires_in_secs is not UNSET:
            field_dict["max_life_expires_in_secs"] = max_life_expires_in_secs
        if on_stop is not UNSET:
            field_dict["on_stop"] = on_stop
        if stopped_because is not UNSET:
            field_dict["stopped_because"] = stopped_because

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

        d = dict(src_dict)
        image = d.pop("image")

        name = d.pop("name")

        owner = d.pop("owner")

        state = VmState(d.pop("state"))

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

        def _parse_stopped_because(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stopped_because = _parse_stopped_because(d.pop("stopped_because", UNSET))

        shared_vm_summary = cls(
            image=image,
            name=name,
            owner=owner,
            state=state,
            degraded=degraded,
            degraded_reason=degraded_reason,
            deletes_in_secs=deletes_in_secs,
            ip_address=ip_address,
            max_life_expires_in_secs=max_life_expires_in_secs,
            on_stop=on_stop,
            stopped_because=stopped_because,
        )

        shared_vm_summary.additional_properties = d
        return shared_vm_summary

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
