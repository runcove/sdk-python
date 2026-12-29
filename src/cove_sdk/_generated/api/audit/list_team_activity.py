from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.team_activity_page import TeamActivityPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    name: str,
    *,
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
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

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

    params["since"] = since

    params["until"] = until

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/teams/{name}/activity".format(
            name=quote(str(name), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | TeamActivityPage | None:
    if response.status_code == 200:
        response_200 = TeamActivityPage.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiError.from_dict(response.json())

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
) -> Response[ApiError | CliTooOldBody | TeamActivityPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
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
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[ApiError | CliTooOldBody | TeamActivityPage]:
    """Read one team's activity

     Cursor-paginated, newest first, at most 100 rows a page. A Cove admin reads every row of the team. A
    team admin reads every row of it, but a row another person made carries no `source_ip`,
    `actor_key_id`, `request_id` or reason. A member reads their own rows and every person's lifecycle,
    session and rename rows on the team's VMs; rows about keys, membership and quota are not shown, and
    `hidden_count` says how many rows of the team they do not read (one total for the whole team,
    whatever filters the request carries). A viewer is refused (403); a person who is not on the team
    gets the 404 an unknown team gets. Rows written before the team was recorded on them are not in it.
    Takes the same filters as `GET /api/audit`.

    Args:
        name (str):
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
        since (str | Unset):
        until (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | TeamActivityPage]
    """

    kwargs = _get_kwargs(
        name=name,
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
        since=since,
        until=until,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    name: str,
    *,
    client: AuthenticatedClient | Client,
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
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> ApiError | CliTooOldBody | TeamActivityPage | None:
    """Read one team's activity

     Cursor-paginated, newest first, at most 100 rows a page. A Cove admin reads every row of the team. A
    team admin reads every row of it, but a row another person made carries no `source_ip`,
    `actor_key_id`, `request_id` or reason. A member reads their own rows and every person's lifecycle,
    session and rename rows on the team's VMs; rows about keys, membership and quota are not shown, and
    `hidden_count` says how many rows of the team they do not read (one total for the whole team,
    whatever filters the request carries). A viewer is refused (403); a person who is not on the team
    gets the 404 an unknown team gets. Rows written before the team was recorded on them are not in it.
    Takes the same filters as `GET /api/audit`.

    Args:
        name (str):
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
        since (str | Unset):
        until (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | TeamActivityPage
    """

    return sync_detailed(
        name=name,
        client=client,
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
        since=since,
        until=until,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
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
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[ApiError | CliTooOldBody | TeamActivityPage]:
    """Read one team's activity

     Cursor-paginated, newest first, at most 100 rows a page. A Cove admin reads every row of the team. A
    team admin reads every row of it, but a row another person made carries no `source_ip`,
    `actor_key_id`, `request_id` or reason. A member reads their own rows and every person's lifecycle,
    session and rename rows on the team's VMs; rows about keys, membership and quota are not shown, and
    `hidden_count` says how many rows of the team they do not read (one total for the whole team,
    whatever filters the request carries). A viewer is refused (403); a person who is not on the team
    gets the 404 an unknown team gets. Rows written before the team was recorded on them are not in it.
    Takes the same filters as `GET /api/audit`.

    Args:
        name (str):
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
        since (str | Unset):
        until (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | TeamActivityPage]
    """

    kwargs = _get_kwargs(
        name=name,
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
        since=since,
        until=until,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient | Client,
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
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> ApiError | CliTooOldBody | TeamActivityPage | None:
    """Read one team's activity

     Cursor-paginated, newest first, at most 100 rows a page. A Cove admin reads every row of the team. A
    team admin reads every row of it, but a row another person made carries no `source_ip`,
    `actor_key_id`, `request_id` or reason. A member reads their own rows and every person's lifecycle,
    session and rename rows on the team's VMs; rows about keys, membership and quota are not shown, and
    `hidden_count` says how many rows of the team they do not read (one total for the whole team,
    whatever filters the request carries). A viewer is refused (403); a person who is not on the team
    gets the 404 an unknown team gets. Rows written before the team was recorded on them are not in it.
    Takes the same filters as `GET /api/audit`.

    Args:
        name (str):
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
        since (str | Unset):
        until (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | TeamActivityPage
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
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
            since=since,
            until=until,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
