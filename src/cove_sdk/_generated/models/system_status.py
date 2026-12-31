from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.local_status import LocalStatus
    from ..models.old_sign_ins import OldSignIns
    from ..models.open_end import OpenEnd
    from ..models.pool_status import PoolStatus
    from ..models.system_status_features import SystemStatusFeatures
    from ..models.user_status import UserStatus


T = TypeVar("T", bound="SystemStatus")


@_attrs_define
class SystemStatus:
    """`GET /system/status` response body: host-wide VM + resource counts.

    Attributes:
        ch_processes (int):
        memory_total_mb (int):
        memory_used_mb (int):
        paused (int):
        pool (list[PoolStatus]):
        running (int):
        stopped (int):
        tap_devices (int):
        features (SystemStatusFeatures | Unset): Each feature an administrator turns on or off, by the name of its line
            under `[features]` in cove.toml, and whether it is on. Absent when the
            server has none, and from older servers.
        local (LocalStatus | None | Unset):
        old_sign_ins (None | OldSignIns | Unset):
        open_ends (list[OpenEnd] | None | Unset): What changes that took access to a VM away ended, and what is still
            not
            confirmed as ended 10 minutes later, the oldest first. `null` when it
            couldn't be read, which is not the same as empty; absent from older
            servers.
        users (list[UserStatus] | Unset):
    """

    ch_processes: int
    memory_total_mb: int
    memory_used_mb: int
    paused: int
    pool: list[PoolStatus]
    running: int
    stopped: int
    tap_devices: int
    features: SystemStatusFeatures | Unset = UNSET
    local: LocalStatus | None | Unset = UNSET
    old_sign_ins: None | OldSignIns | Unset = UNSET
    open_ends: list[OpenEnd] | None | Unset = UNSET
    users: list[UserStatus] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.local_status import LocalStatus
        from ..models.old_sign_ins import OldSignIns

        ch_processes = self.ch_processes

        memory_total_mb = self.memory_total_mb

        memory_used_mb = self.memory_used_mb

        paused = self.paused

        pool = []
        for pool_item_data in self.pool:
            pool_item = pool_item_data.to_dict()
            pool.append(pool_item)

        running = self.running

        stopped = self.stopped

        tap_devices = self.tap_devices

        features: dict[str, Any] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features.to_dict()

        local: dict[str, Any] | None | Unset
        if isinstance(self.local, Unset):
            local = UNSET
        elif isinstance(self.local, LocalStatus):
            local = self.local.to_dict()
        else:
            local = self.local

        old_sign_ins: dict[str, Any] | None | Unset
        if isinstance(self.old_sign_ins, Unset):
            old_sign_ins = UNSET
        elif isinstance(self.old_sign_ins, OldSignIns):
            old_sign_ins = self.old_sign_ins.to_dict()
        else:
            old_sign_ins = self.old_sign_ins

        open_ends: list[dict[str, Any]] | None | Unset
        if isinstance(self.open_ends, Unset):
            open_ends = UNSET
        elif isinstance(self.open_ends, list):
            open_ends = []
            for open_ends_type_0_item_data in self.open_ends:
                open_ends_type_0_item = open_ends_type_0_item_data.to_dict()
                open_ends.append(open_ends_type_0_item)

        else:
            open_ends = self.open_ends

        users: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.users, Unset):
            users = []
            for users_item_data in self.users:
                users_item = users_item_data.to_dict()
                users.append(users_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ch_processes": ch_processes,
                "memory_total_mb": memory_total_mb,
                "memory_used_mb": memory_used_mb,
                "paused": paused,
                "pool": pool,
                "running": running,
                "stopped": stopped,
                "tap_devices": tap_devices,
            }
        )
        if features is not UNSET:
            field_dict["features"] = features
        if local is not UNSET:
            field_dict["local"] = local
        if old_sign_ins is not UNSET:
            field_dict["old_sign_ins"] = old_sign_ins
        if open_ends is not UNSET:
            field_dict["open_ends"] = open_ends
        if users is not UNSET:
            field_dict["users"] = users

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.local_status import LocalStatus
        from ..models.old_sign_ins import OldSignIns
        from ..models.open_end import OpenEnd
        from ..models.pool_status import PoolStatus
        from ..models.system_status_features import (
            SystemStatusFeatures,
        )
        from ..models.user_status import UserStatus

        d = dict(src_dict)
        ch_processes = d.pop("ch_processes")

        memory_total_mb = d.pop("memory_total_mb")

        memory_used_mb = d.pop("memory_used_mb")

        paused = d.pop("paused")

        pool = []
        _pool = d.pop("pool")
        for pool_item_data in _pool:
            pool_item = PoolStatus.from_dict(pool_item_data)

            pool.append(pool_item)

        running = d.pop("running")

        stopped = d.pop("stopped")

        tap_devices = d.pop("tap_devices")

        _features = d.pop("features", UNSET)
        features: SystemStatusFeatures | Unset
        if isinstance(_features, Unset):
            features = UNSET
        else:
            features = SystemStatusFeatures.from_dict(_features)

        def _parse_local(data: object) -> LocalStatus | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                local_type_1 = LocalStatus.from_dict(data)

                return local_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LocalStatus | None | Unset, data)

        local = _parse_local(d.pop("local", UNSET))

        def _parse_old_sign_ins(data: object) -> None | OldSignIns | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                old_sign_ins_type_1 = OldSignIns.from_dict(data)

                return old_sign_ins_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OldSignIns | Unset, data)

        old_sign_ins = _parse_old_sign_ins(d.pop("old_sign_ins", UNSET))

        def _parse_open_ends(data: object) -> list[OpenEnd] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                open_ends_type_0 = []
                _open_ends_type_0 = data
                for open_ends_type_0_item_data in _open_ends_type_0:
                    open_ends_type_0_item = OpenEnd.from_dict(
                        open_ends_type_0_item_data
                    )

                    open_ends_type_0.append(open_ends_type_0_item)

                return open_ends_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenEnd] | None | Unset, data)

        open_ends = _parse_open_ends(d.pop("open_ends", UNSET))

        _users = d.pop("users", UNSET)
        users: list[UserStatus] | Unset = UNSET
        if _users is not UNSET:
            users = []
            for users_item_data in _users:
                users_item = UserStatus.from_dict(users_item_data)

                users.append(users_item)

        system_status = cls(
            ch_processes=ch_processes,
            memory_total_mb=memory_total_mb,
            memory_used_mb=memory_used_mb,
            paused=paused,
            pool=pool,
            running=running,
            stopped=stopped,
            tap_devices=tap_devices,
            features=features,
            local=local,
            old_sign_ins=old_sign_ins,
            open_ends=open_ends,
            users=users,
        )

        system_status.additional_properties = d
        return system_status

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
