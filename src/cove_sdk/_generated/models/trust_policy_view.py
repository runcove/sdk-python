from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="TrustPolicyView")


@_attrs_define
class TrustPolicyView:
    """A CI trust policy: which CI jobs may sign in, as which service identity,
    and with what. `GET /api/admin/trust` item and the policy in the other
    answers.

        Attributes:
            allow_pull_request (bool): A plain GitHub pull-request event may sign in; other providers' pull requests never
                do.
            created_at (datetime.datetime):
            created_by (str):
            issuer (str): The `iss` the provider's job tokens carry; an exact match.
            limit (str): `created` (only VMs the job creates) or `all` (every VM the service
                identity owns).
            name (str):
            owner_id (str): The repository owner's immutable id at the provider.
            protected_refs (bool): Any ref the provider reports as protected is trusted too.
            provider (str): `github`, `forgejo`, `gitea` or `gitlab`.
            refs (list[str]): The refs a job may run on, exact (a trailing `*` only with
                `wildcards`).
            repo_id (str): The repository's immutable id at the provider. Matched against the
                token; the name is not.
            repo_name (str): The repository's name when the policy was written. Shown, never matched.
            role (str): `look` or `work`.
            service (str): The service identity (`svc:<name>`) that owns what the job creates.
            ttl_secs (int): How long a sign-in made under this policy lasts, seconds.
            wildcards (bool):
            allow_events (list[str] | Unset): Events beyond the provider's defaults that may sign in; `workflow_run` never
                does.
            environment (None | str | Unset):
            workflow (None | str | Unset): The workflow that must have run, as the token names it.
    """

    allow_pull_request: bool
    created_at: datetime.datetime
    created_by: str
    issuer: str
    limit: str
    name: str
    owner_id: str
    protected_refs: bool
    provider: str
    refs: list[str]
    repo_id: str
    repo_name: str
    role: str
    service: str
    ttl_secs: int
    wildcards: bool
    allow_events: list[str] | Unset = UNSET
    environment: None | str | Unset = UNSET
    workflow: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allow_pull_request = self.allow_pull_request

        created_at = self.created_at.isoformat()

        created_by = self.created_by

        issuer = self.issuer

        limit = self.limit

        name = self.name

        owner_id = self.owner_id

        protected_refs = self.protected_refs

        provider = self.provider

        refs = self.refs

        repo_id = self.repo_id

        repo_name = self.repo_name

        role = self.role

        service = self.service

        ttl_secs = self.ttl_secs

        wildcards = self.wildcards

        allow_events: list[str] | Unset = UNSET
        if not isinstance(self.allow_events, Unset):
            allow_events = self.allow_events

        environment: None | str | Unset
        if isinstance(self.environment, Unset):
            environment = UNSET
        else:
            environment = self.environment

        workflow: None | str | Unset
        if isinstance(self.workflow, Unset):
            workflow = UNSET
        else:
            workflow = self.workflow

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allow_pull_request": allow_pull_request,
                "created_at": created_at,
                "created_by": created_by,
                "issuer": issuer,
                "limit": limit,
                "name": name,
                "owner_id": owner_id,
                "protected_refs": protected_refs,
                "provider": provider,
                "refs": refs,
                "repo_id": repo_id,
                "repo_name": repo_name,
                "role": role,
                "service": service,
                "ttl_secs": ttl_secs,
                "wildcards": wildcards,
            }
        )
        if allow_events is not UNSET:
            field_dict["allow_events"] = allow_events
        if environment is not UNSET:
            field_dict["environment"] = environment
        if workflow is not UNSET:
            field_dict["workflow"] = workflow

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        allow_pull_request = d.pop("allow_pull_request")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by = d.pop("created_by")

        issuer = d.pop("issuer")

        limit = d.pop("limit")

        name = d.pop("name")

        owner_id = d.pop("owner_id")

        protected_refs = d.pop("protected_refs")

        provider = d.pop("provider")

        refs = cast(list[str], d.pop("refs"))

        repo_id = d.pop("repo_id")

        repo_name = d.pop("repo_name")

        role = d.pop("role")

        service = d.pop("service")

        ttl_secs = d.pop("ttl_secs")

        wildcards = d.pop("wildcards")

        allow_events = cast(list[str], d.pop("allow_events", UNSET))

        def _parse_environment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        environment = _parse_environment(d.pop("environment", UNSET))

        def _parse_workflow(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workflow = _parse_workflow(d.pop("workflow", UNSET))

        trust_policy_view = cls(
            allow_pull_request=allow_pull_request,
            created_at=created_at,
            created_by=created_by,
            issuer=issuer,
            limit=limit,
            name=name,
            owner_id=owner_id,
            protected_refs=protected_refs,
            provider=provider,
            refs=refs,
            repo_id=repo_id,
            repo_name=repo_name,
            role=role,
            service=service,
            ttl_secs=ttl_secs,
            wildcards=wildcards,
            allow_events=allow_events,
            environment=environment,
            workflow=workflow,
        )

        trust_policy_view.additional_properties = d
        return trust_policy_view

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
