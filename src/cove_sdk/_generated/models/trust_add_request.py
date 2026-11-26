from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="TrustAddRequest")


@_attrs_define
class TrustAddRequest:
    """`PUT /api/admin/trust/{name}` request body.

    Attributes:
        provider (str): `github`, `forgejo`, `gitea` or `gitlab`.
        role (str): `look` or `work`.
        service (str): The owning service identity, `svc:<name>`.
        allow_events (list[str] | Unset): Events beyond the provider's defaults (GitHub, Forgejo and Gitea:
            `push`, `workflow_dispatch`, `schedule`, `release`; GitLab: `push`,
            `web`, `schedule`, `api`) that may sign in under this policy.
            `workflow_run` and `pull_request_target` can never be allowed.
        allow_pull_request (bool | Unset): Let a plain GitHub pull-request event sign in; other providers' pull requests
            never do.
        allow_wildcards (bool | Unset): Allow a trailing `*` in a ref.
        environment (None | str | Unset):
        issuer (None | str | Unset): The provider's issuer address. Left out, GitHub and GitLab.com use
            their own; every other provider needs it.
        limit (None | str | Unset): `created` (the default) or `all`.
        owner_id (None | str | Unset):
        protected_refs (bool | Unset): Trust every ref the provider reports as protected.
        refs (list[str] | Unset): Exact refs (`refs/heads/main`).
        replace (bool | Unset): Replace the policy of this name, if there is one.
        repo (None | str | Unset): `owner/name`: looked up through the provider's public API for the
            ids. Either this or both ids.
        repo_id (None | str | Unset):
        ttl_secs (int | None | Unset): Lifetime of a sign-in, seconds: 900 to 3600 (default 1800).
        workflow (None | str | Unset):
    """

    provider: str
    role: str
    service: str
    allow_events: list[str] | Unset = UNSET
    allow_pull_request: bool | Unset = UNSET
    allow_wildcards: bool | Unset = UNSET
    environment: None | str | Unset = UNSET
    issuer: None | str | Unset = UNSET
    limit: None | str | Unset = UNSET
    owner_id: None | str | Unset = UNSET
    protected_refs: bool | Unset = UNSET
    refs: list[str] | Unset = UNSET
    replace: bool | Unset = UNSET
    repo: None | str | Unset = UNSET
    repo_id: None | str | Unset = UNSET
    ttl_secs: int | None | Unset = UNSET
    workflow: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        role = self.role

        service = self.service

        allow_events: list[str] | Unset = UNSET
        if not isinstance(self.allow_events, Unset):
            allow_events = self.allow_events

        allow_pull_request = self.allow_pull_request

        allow_wildcards = self.allow_wildcards

        environment: None | str | Unset
        if isinstance(self.environment, Unset):
            environment = UNSET
        else:
            environment = self.environment

        issuer: None | str | Unset
        if isinstance(self.issuer, Unset):
            issuer = UNSET
        else:
            issuer = self.issuer

        limit: None | str | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        owner_id: None | str | Unset
        if isinstance(self.owner_id, Unset):
            owner_id = UNSET
        else:
            owner_id = self.owner_id

        protected_refs = self.protected_refs

        refs: list[str] | Unset = UNSET
        if not isinstance(self.refs, Unset):
            refs = self.refs

        replace = self.replace

        repo: None | str | Unset
        if isinstance(self.repo, Unset):
            repo = UNSET
        else:
            repo = self.repo

        repo_id: None | str | Unset
        if isinstance(self.repo_id, Unset):
            repo_id = UNSET
        else:
            repo_id = self.repo_id

        ttl_secs: int | None | Unset
        if isinstance(self.ttl_secs, Unset):
            ttl_secs = UNSET
        else:
            ttl_secs = self.ttl_secs

        workflow: None | str | Unset
        if isinstance(self.workflow, Unset):
            workflow = UNSET
        else:
            workflow = self.workflow

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "role": role,
                "service": service,
            }
        )
        if allow_events is not UNSET:
            field_dict["allow_events"] = allow_events
        if allow_pull_request is not UNSET:
            field_dict["allow_pull_request"] = allow_pull_request
        if allow_wildcards is not UNSET:
            field_dict["allow_wildcards"] = allow_wildcards
        if environment is not UNSET:
            field_dict["environment"] = environment
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if limit is not UNSET:
            field_dict["limit"] = limit
        if owner_id is not UNSET:
            field_dict["owner_id"] = owner_id
        if protected_refs is not UNSET:
            field_dict["protected_refs"] = protected_refs
        if refs is not UNSET:
            field_dict["refs"] = refs
        if replace is not UNSET:
            field_dict["replace"] = replace
        if repo is not UNSET:
            field_dict["repo"] = repo
        if repo_id is not UNSET:
            field_dict["repo_id"] = repo_id
        if ttl_secs is not UNSET:
            field_dict["ttl_secs"] = ttl_secs
        if workflow is not UNSET:
            field_dict["workflow"] = workflow

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider = d.pop("provider")

        role = d.pop("role")

        service = d.pop("service")

        allow_events = cast(list[str], d.pop("allow_events", UNSET))

        allow_pull_request = d.pop("allow_pull_request", UNSET)

        allow_wildcards = d.pop("allow_wildcards", UNSET)

        def _parse_environment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        environment = _parse_environment(d.pop("environment", UNSET))

        def _parse_issuer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issuer = _parse_issuer(d.pop("issuer", UNSET))

        def _parse_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        def _parse_owner_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_id = _parse_owner_id(d.pop("owner_id", UNSET))

        protected_refs = d.pop("protected_refs", UNSET)

        refs = cast(list[str], d.pop("refs", UNSET))

        replace = d.pop("replace", UNSET)

        def _parse_repo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        repo = _parse_repo(d.pop("repo", UNSET))

        def _parse_repo_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        repo_id = _parse_repo_id(d.pop("repo_id", UNSET))

        def _parse_ttl_secs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ttl_secs = _parse_ttl_secs(d.pop("ttl_secs", UNSET))

        def _parse_workflow(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workflow = _parse_workflow(d.pop("workflow", UNSET))

        trust_add_request = cls(
            provider=provider,
            role=role,
            service=service,
            allow_events=allow_events,
            allow_pull_request=allow_pull_request,
            allow_wildcards=allow_wildcards,
            environment=environment,
            issuer=issuer,
            limit=limit,
            owner_id=owner_id,
            protected_refs=protected_refs,
            refs=refs,
            replace=replace,
            repo=repo,
            repo_id=repo_id,
            ttl_secs=ttl_secs,
            workflow=workflow,
        )

        return trust_add_request
