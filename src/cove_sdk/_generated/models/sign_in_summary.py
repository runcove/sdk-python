from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SignInSummary")


@_attrs_define
class SignInSummary:
    """`GET /api/me/signins` item: one of the caller's live sign-ins, a cove CLI
    on a machine or an agent they approved.

        Attributes:
            created_at (datetime.datetime):
            expires_at (datetime.datetime): When it ends if it is not used again (renewed by use).
            hard_expires_at (datetime.datetime): When it ends whatever happens: `app_max_lifetime_days` after a CLI
                sign-in (90 by default), `agent_max_lifetime_days` after an agent's
                (30 by default).
            id (str): The sign-in's id (`app_…`): what `DELETE /api/me/signins/{id}`
                takes, and the audit log's `actor_key_id` for what it does.
            kind (str): `cli` (the person's own cove CLI) or `agent`.
            agent (None | str | Unset): For an agent, its name as it claimed it.
            from_address (None | str | Unset): For a `device_link` sign-in, the address its request came from.
            last_used_at (datetime.datetime | None | Unset):
            limit (None | str | Unset): For an agent, `created` (only VMs it creates) or `all`.
            machine (None | str | Unset): The machine it signed in from, as it claimed it.
            role (None | str | Unset): For an agent, `look` or `work`.
            via (None | str | Unset): For a CLI sign-in, how it was made: `browser` (the browser on its own
                machine) or `device_link` (a link and a code approved in a browser,
                possibly on another machine). Absent for an agent.
    """

    created_at: datetime.datetime
    expires_at: datetime.datetime
    hard_expires_at: datetime.datetime
    id: str
    kind: str
    agent: None | str | Unset = UNSET
    from_address: None | str | Unset = UNSET
    last_used_at: datetime.datetime | None | Unset = UNSET
    limit: None | str | Unset = UNSET
    machine: None | str | Unset = UNSET
    role: None | str | Unset = UNSET
    via: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        expires_at = self.expires_at.isoformat()

        hard_expires_at = self.hard_expires_at.isoformat()

        id = self.id

        kind = self.kind

        agent: None | str | Unset
        if isinstance(self.agent, Unset):
            agent = UNSET
        else:
            agent = self.agent

        from_address: None | str | Unset
        if isinstance(self.from_address, Unset):
            from_address = UNSET
        else:
            from_address = self.from_address

        last_used_at: None | str | Unset
        if isinstance(self.last_used_at, Unset):
            last_used_at = UNSET
        elif isinstance(self.last_used_at, datetime.datetime):
            last_used_at = self.last_used_at.isoformat()
        else:
            last_used_at = self.last_used_at

        limit: None | str | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        machine: None | str | Unset
        if isinstance(self.machine, Unset):
            machine = UNSET
        else:
            machine = self.machine

        role: None | str | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role

        via: None | str | Unset
        if isinstance(self.via, Unset):
            via = UNSET
        else:
            via = self.via

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "expires_at": expires_at,
                "hard_expires_at": hard_expires_at,
                "id": id,
                "kind": kind,
            }
        )
        if agent is not UNSET:
            field_dict["agent"] = agent
        if from_address is not UNSET:
            field_dict["from_address"] = from_address
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at
        if limit is not UNSET:
            field_dict["limit"] = limit
        if machine is not UNSET:
            field_dict["machine"] = machine
        if role is not UNSET:
            field_dict["role"] = role
        if via is not UNSET:
            field_dict["via"] = via

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        hard_expires_at = datetime.datetime.fromisoformat(d.pop("hard_expires_at"))

        id = d.pop("id")

        kind = d.pop("kind")

        def _parse_agent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent = _parse_agent(d.pop("agent", UNSET))

        def _parse_from_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        from_address = _parse_from_address(d.pop("from_address", UNSET))

        def _parse_last_used_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_used_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_used_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_used_at = _parse_last_used_at(d.pop("last_used_at", UNSET))

        def _parse_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        def _parse_machine(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        machine = _parse_machine(d.pop("machine", UNSET))

        def _parse_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role = _parse_role(d.pop("role", UNSET))

        def _parse_via(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        via = _parse_via(d.pop("via", UNSET))

        sign_in_summary = cls(
            created_at=created_at,
            expires_at=expires_at,
            hard_expires_at=hard_expires_at,
            id=id,
            kind=kind,
            agent=agent,
            from_address=from_address,
            last_used_at=last_used_at,
            limit=limit,
            machine=machine,
            role=role,
            via=via,
        )

        sign_in_summary.additional_properties = d
        return sign_in_summary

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
