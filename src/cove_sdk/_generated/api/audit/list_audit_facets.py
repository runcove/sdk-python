from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.audit_facets import AuditFacets
from ...models.cli_too_old_body import CliTooOldBody
from ...models.scope_denied_body import ScopeDeniedBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    column: str,
    q: str | Unset = UNSET,
    vm: list[str] | Unset = UNSET,
    user: list[str] | Unset = UNSET,
    kind: list[str] | Unset = UNSET,
    kind_group: list[str] | Unset = UNSET,
    key: list[str] | Unset = UNSET,
    key_id: list[str] | Unset = UNSET,
    source_ip: list[str] | Unset = UNSET,
    not_vm: list[str] | Unset = UNSET,
    not_user: list[str] | Unset = UNSET,
    not_kind: list[str] | Unset = UNSET,
    not_kind_group: list[str] | Unset = UNSET,
    not_key: list[str] | Unset = UNSET,
    not_key_id: list[str] | Unset = UNSET,
    not_source_ip: list[str] | Unset = UNSET,
    who: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["column"] = column

    params["q"] = q

    json_vm: list[str] | Unset = UNSET
    if not isinstance(vm, Unset):
        json_vm = vm

    params["vm"] = json_vm

    json_user: list[str] | Unset = UNSET
    if not isinstance(user, Unset):
        json_user = user

    params["user"] = json_user

    json_kind: list[str] | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind

    params["kind"] = json_kind

    json_kind_group: list[str] | Unset = UNSET
    if not isinstance(kind_group, Unset):
        json_kind_group = kind_group

    params["kind_group"] = json_kind_group

    json_key: list[str] | Unset = UNSET
    if not isinstance(key, Unset):
        json_key = key

    params["key"] = json_key

    json_key_id: list[str] | Unset = UNSET
    if not isinstance(key_id, Unset):
        json_key_id = key_id

    params["key_id"] = json_key_id

    json_source_ip: list[str] | Unset = UNSET
    if not isinstance(source_ip, Unset):
        json_source_ip = source_ip

    params["source_ip"] = json_source_ip

    json_not_vm: list[str] | Unset = UNSET
    if not isinstance(not_vm, Unset):
        json_not_vm = not_vm

    params["not_vm"] = json_not_vm

    json_not_user: list[str] | Unset = UNSET
    if not isinstance(not_user, Unset):
        json_not_user = not_user

    params["not_user"] = json_not_user

    json_not_kind: list[str] | Unset = UNSET
    if not isinstance(not_kind, Unset):
        json_not_kind = not_kind

    params["not_kind"] = json_not_kind

    json_not_kind_group: list[str] | Unset = UNSET
    if not isinstance(not_kind_group, Unset):
        json_not_kind_group = not_kind_group

    params["not_kind_group"] = json_not_kind_group

    json_not_key: list[str] | Unset = UNSET
    if not isinstance(not_key, Unset):
        json_not_key = not_key

    params["not_key"] = json_not_key

    json_not_key_id: list[str] | Unset = UNSET
    if not isinstance(not_key_id, Unset):
        json_not_key_id = not_key_id

    params["not_key_id"] = json_not_key_id

    json_not_source_ip: list[str] | Unset = UNSET
    if not isinstance(not_source_ip, Unset):
        json_not_source_ip = not_source_ip

    params["not_source_ip"] = json_not_source_ip

    params["who"] = who

    params["since"] = since

    params["until"] = until

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/audit/facets",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | AuditFacets | CliTooOldBody | ScopeDeniedBody | None:
    if response.status_code == 200:
        response_200 = AuditFacets.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ScopeDeniedBody.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ApiError.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ApiError.from_dict(response.json())

        return response_422

    if response.status_code == 426:
        response_426 = CliTooOldBody.from_dict(response.json())

        return response_426

    if response.status_code == 429:
        response_429 = ApiError.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | AuditFacets | CliTooOldBody | ScopeDeniedBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    column: str,
    q: str | Unset = UNSET,
    vm: list[str] | Unset = UNSET,
    user: list[str] | Unset = UNSET,
    kind: list[str] | Unset = UNSET,
    kind_group: list[str] | Unset = UNSET,
    key: list[str] | Unset = UNSET,
    key_id: list[str] | Unset = UNSET,
    source_ip: list[str] | Unset = UNSET,
    not_vm: list[str] | Unset = UNSET,
    not_user: list[str] | Unset = UNSET,
    not_kind: list[str] | Unset = UNSET,
    not_kind_group: list[str] | Unset = UNSET,
    not_key: list[str] | Unset = UNSET,
    not_key_id: list[str] | Unset = UNSET,
    not_source_ip: list[str] | Unset = UNSET,
    who: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
) -> Response[ApiError | AuditFacets | CliTooOldBody | ScopeDeniedBody]:
    """Count the values of one column of the activity list

     The choices of one column's filter menu, each with how many rows it would show: the number `GET
    /api/audit` returns with only that value ticked and every other filter of the request on. The
    column's own filter is ignored (`kind` ignores `kind` and `kind_group`, `key` ignores `key` and
    `key_id`, each with its `not_` twin, and `time` ignores `since` and `until`), so a menu shows every
    choice, not only the ticked ones. The caller sees exactly the rows the list shows them, and nothing
    the list redacts is a value: for anyone but a Cove admin the `user` column holds the caller's own
    name, and under `who=others_on_mine` or `who=anyone` also each person whose rows on the caller's VMs
    that read shows (never a purged actor or a worker host), a `key` value is counted only on rows whose
    key the caller would see (so under `who=others_on_mine` the `key` column is empty), and a VM or key
    is named only if the caller may read it. `column=time` has the three values `24h`, `7d` and `any`.
    At most 100 values, by count descending then value, but every event kind the server names, however
    many; `truncated` says more existed; `matching` is how many rows the list shows under every filter,
    the column's own included. Takes the filters of `GET /api/audit`, `who` included, but no cursor or
    limit; `team` is 400.

    Args:
        column (str):
        q (str | Unset):
        vm (list[str] | Unset):
        user (list[str] | Unset):
        kind (list[str] | Unset):
        kind_group (list[str] | Unset):
        key (list[str] | Unset):
        key_id (list[str] | Unset):
        source_ip (list[str] | Unset):
        not_vm (list[str] | Unset):
        not_user (list[str] | Unset):
        not_kind (list[str] | Unset):
        not_kind_group (list[str] | Unset):
        not_key (list[str] | Unset):
        not_key_id (list[str] | Unset):
        not_source_ip (list[str] | Unset):
        who (str | Unset):
        since (str | Unset):
        until (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | AuditFacets | CliTooOldBody | ScopeDeniedBody]
    """

    kwargs = _get_kwargs(
        column=column,
        q=q,
        vm=vm,
        user=user,
        kind=kind,
        kind_group=kind_group,
        key=key,
        key_id=key_id,
        source_ip=source_ip,
        not_vm=not_vm,
        not_user=not_user,
        not_kind=not_kind,
        not_kind_group=not_kind_group,
        not_key=not_key,
        not_key_id=not_key_id,
        not_source_ip=not_source_ip,
        who=who,
        since=since,
        until=until,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    column: str,
    q: str | Unset = UNSET,
    vm: list[str] | Unset = UNSET,
    user: list[str] | Unset = UNSET,
    kind: list[str] | Unset = UNSET,
    kind_group: list[str] | Unset = UNSET,
    key: list[str] | Unset = UNSET,
    key_id: list[str] | Unset = UNSET,
    source_ip: list[str] | Unset = UNSET,
    not_vm: list[str] | Unset = UNSET,
    not_user: list[str] | Unset = UNSET,
    not_kind: list[str] | Unset = UNSET,
    not_kind_group: list[str] | Unset = UNSET,
    not_key: list[str] | Unset = UNSET,
    not_key_id: list[str] | Unset = UNSET,
    not_source_ip: list[str] | Unset = UNSET,
    who: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
) -> ApiError | AuditFacets | CliTooOldBody | ScopeDeniedBody | None:
    """Count the values of one column of the activity list

     The choices of one column's filter menu, each with how many rows it would show: the number `GET
    /api/audit` returns with only that value ticked and every other filter of the request on. The
    column's own filter is ignored (`kind` ignores `kind` and `kind_group`, `key` ignores `key` and
    `key_id`, each with its `not_` twin, and `time` ignores `since` and `until`), so a menu shows every
    choice, not only the ticked ones. The caller sees exactly the rows the list shows them, and nothing
    the list redacts is a value: for anyone but a Cove admin the `user` column holds the caller's own
    name, and under `who=others_on_mine` or `who=anyone` also each person whose rows on the caller's VMs
    that read shows (never a purged actor or a worker host), a `key` value is counted only on rows whose
    key the caller would see (so under `who=others_on_mine` the `key` column is empty), and a VM or key
    is named only if the caller may read it. `column=time` has the three values `24h`, `7d` and `any`.
    At most 100 values, by count descending then value, but every event kind the server names, however
    many; `truncated` says more existed; `matching` is how many rows the list shows under every filter,
    the column's own included. Takes the filters of `GET /api/audit`, `who` included, but no cursor or
    limit; `team` is 400.

    Args:
        column (str):
        q (str | Unset):
        vm (list[str] | Unset):
        user (list[str] | Unset):
        kind (list[str] | Unset):
        kind_group (list[str] | Unset):
        key (list[str] | Unset):
        key_id (list[str] | Unset):
        source_ip (list[str] | Unset):
        not_vm (list[str] | Unset):
        not_user (list[str] | Unset):
        not_kind (list[str] | Unset):
        not_kind_group (list[str] | Unset):
        not_key (list[str] | Unset):
        not_key_id (list[str] | Unset):
        not_source_ip (list[str] | Unset):
        who (str | Unset):
        since (str | Unset):
        until (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | AuditFacets | CliTooOldBody | ScopeDeniedBody
    """

    return sync_detailed(
        client=client,
        column=column,
        q=q,
        vm=vm,
        user=user,
        kind=kind,
        kind_group=kind_group,
        key=key,
        key_id=key_id,
        source_ip=source_ip,
        not_vm=not_vm,
        not_user=not_user,
        not_kind=not_kind,
        not_kind_group=not_kind_group,
        not_key=not_key,
        not_key_id=not_key_id,
        not_source_ip=not_source_ip,
        who=who,
        since=since,
        until=until,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    column: str,
    q: str | Unset = UNSET,
    vm: list[str] | Unset = UNSET,
    user: list[str] | Unset = UNSET,
    kind: list[str] | Unset = UNSET,
    kind_group: list[str] | Unset = UNSET,
    key: list[str] | Unset = UNSET,
    key_id: list[str] | Unset = UNSET,
    source_ip: list[str] | Unset = UNSET,
    not_vm: list[str] | Unset = UNSET,
    not_user: list[str] | Unset = UNSET,
    not_kind: list[str] | Unset = UNSET,
    not_kind_group: list[str] | Unset = UNSET,
    not_key: list[str] | Unset = UNSET,
    not_key_id: list[str] | Unset = UNSET,
    not_source_ip: list[str] | Unset = UNSET,
    who: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
) -> Response[ApiError | AuditFacets | CliTooOldBody | ScopeDeniedBody]:
    """Count the values of one column of the activity list

     The choices of one column's filter menu, each with how many rows it would show: the number `GET
    /api/audit` returns with only that value ticked and every other filter of the request on. The
    column's own filter is ignored (`kind` ignores `kind` and `kind_group`, `key` ignores `key` and
    `key_id`, each with its `not_` twin, and `time` ignores `since` and `until`), so a menu shows every
    choice, not only the ticked ones. The caller sees exactly the rows the list shows them, and nothing
    the list redacts is a value: for anyone but a Cove admin the `user` column holds the caller's own
    name, and under `who=others_on_mine` or `who=anyone` also each person whose rows on the caller's VMs
    that read shows (never a purged actor or a worker host), a `key` value is counted only on rows whose
    key the caller would see (so under `who=others_on_mine` the `key` column is empty), and a VM or key
    is named only if the caller may read it. `column=time` has the three values `24h`, `7d` and `any`.
    At most 100 values, by count descending then value, but every event kind the server names, however
    many; `truncated` says more existed; `matching` is how many rows the list shows under every filter,
    the column's own included. Takes the filters of `GET /api/audit`, `who` included, but no cursor or
    limit; `team` is 400.

    Args:
        column (str):
        q (str | Unset):
        vm (list[str] | Unset):
        user (list[str] | Unset):
        kind (list[str] | Unset):
        kind_group (list[str] | Unset):
        key (list[str] | Unset):
        key_id (list[str] | Unset):
        source_ip (list[str] | Unset):
        not_vm (list[str] | Unset):
        not_user (list[str] | Unset):
        not_kind (list[str] | Unset):
        not_kind_group (list[str] | Unset):
        not_key (list[str] | Unset):
        not_key_id (list[str] | Unset):
        not_source_ip (list[str] | Unset):
        who (str | Unset):
        since (str | Unset):
        until (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | AuditFacets | CliTooOldBody | ScopeDeniedBody]
    """

    kwargs = _get_kwargs(
        column=column,
        q=q,
        vm=vm,
        user=user,
        kind=kind,
        kind_group=kind_group,
        key=key,
        key_id=key_id,
        source_ip=source_ip,
        not_vm=not_vm,
        not_user=not_user,
        not_kind=not_kind,
        not_kind_group=not_kind_group,
        not_key=not_key,
        not_key_id=not_key_id,
        not_source_ip=not_source_ip,
        who=who,
        since=since,
        until=until,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    column: str,
    q: str | Unset = UNSET,
    vm: list[str] | Unset = UNSET,
    user: list[str] | Unset = UNSET,
    kind: list[str] | Unset = UNSET,
    kind_group: list[str] | Unset = UNSET,
    key: list[str] | Unset = UNSET,
    key_id: list[str] | Unset = UNSET,
    source_ip: list[str] | Unset = UNSET,
    not_vm: list[str] | Unset = UNSET,
    not_user: list[str] | Unset = UNSET,
    not_kind: list[str] | Unset = UNSET,
    not_kind_group: list[str] | Unset = UNSET,
    not_key: list[str] | Unset = UNSET,
    not_key_id: list[str] | Unset = UNSET,
    not_source_ip: list[str] | Unset = UNSET,
    who: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
) -> ApiError | AuditFacets | CliTooOldBody | ScopeDeniedBody | None:
    """Count the values of one column of the activity list

     The choices of one column's filter menu, each with how many rows it would show: the number `GET
    /api/audit` returns with only that value ticked and every other filter of the request on. The
    column's own filter is ignored (`kind` ignores `kind` and `kind_group`, `key` ignores `key` and
    `key_id`, each with its `not_` twin, and `time` ignores `since` and `until`), so a menu shows every
    choice, not only the ticked ones. The caller sees exactly the rows the list shows them, and nothing
    the list redacts is a value: for anyone but a Cove admin the `user` column holds the caller's own
    name, and under `who=others_on_mine` or `who=anyone` also each person whose rows on the caller's VMs
    that read shows (never a purged actor or a worker host), a `key` value is counted only on rows whose
    key the caller would see (so under `who=others_on_mine` the `key` column is empty), and a VM or key
    is named only if the caller may read it. `column=time` has the three values `24h`, `7d` and `any`.
    At most 100 values, by count descending then value, but every event kind the server names, however
    many; `truncated` says more existed; `matching` is how many rows the list shows under every filter,
    the column's own included. Takes the filters of `GET /api/audit`, `who` included, but no cursor or
    limit; `team` is 400.

    Args:
        column (str):
        q (str | Unset):
        vm (list[str] | Unset):
        user (list[str] | Unset):
        kind (list[str] | Unset):
        kind_group (list[str] | Unset):
        key (list[str] | Unset):
        key_id (list[str] | Unset):
        source_ip (list[str] | Unset):
        not_vm (list[str] | Unset):
        not_user (list[str] | Unset):
        not_kind (list[str] | Unset):
        not_kind_group (list[str] | Unset):
        not_key (list[str] | Unset):
        not_key_id (list[str] | Unset):
        not_source_ip (list[str] | Unset):
        who (str | Unset):
        since (str | Unset):
        until (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | AuditFacets | CliTooOldBody | ScopeDeniedBody
    """

    return (
        await asyncio_detailed(
            client=client,
            column=column,
            q=q,
            vm=vm,
            user=user,
            kind=kind,
            kind_group=kind_group,
            key=key,
            key_id=key_id,
            source_ip=source_ip,
            not_vm=not_vm,
            not_user=not_user,
            not_kind=not_kind,
            not_kind_group=not_kind_group,
            not_key=not_key,
            not_key_id=not_key_id,
            not_source_ip=not_source_ip,
            who=who,
            since=since,
            until=until,
        )
    ).parsed
