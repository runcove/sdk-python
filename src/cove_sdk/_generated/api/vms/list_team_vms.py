from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.scope_denied_body import ScopeDeniedBody
from ...models.team_vm_page import TeamVmPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    name: str,
    *,
    state: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["state"] = state

    params["limit"] = limit

    params["cursor"] = cursor

    json_tag: list[str] | Unset = UNSET
    if not isinstance(tag, Unset):
        json_tag = tag

    params["tag"] = json_tag

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/teams/{name}/vms".format(
            name=quote(str(name), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | ScopeDeniedBody | TeamVmPage | None:
    if response.status_code == 200:
        response_200 = TeamVmPage.from_dict(response.json())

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
) -> Response[ApiError | CliTooOldBody | ScopeDeniedBody | TeamVmPage]:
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
    state: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
) -> Response[ApiError | CliTooOldBody | ScopeDeniedBody | TeamVmPage]:
    """List a team's VMs

     The VMs attributed to the team, with the team's quota limits and current use, for a live member of
    the team (an administrator may list any team). The rows are in the stable `TeamVm` shape; every key
    is always present and a value that does not apply is `null`. `state`, `tag`, `limit` and `cursor`
    apply as for `GET /api/vms`: ordered by `name` ascending, `next_cursor` `null` on the last page, and
    a `Link: </api/teams/{name}/vms?cursor=...>; rel="next"` header while another page exists. The quota
    is the whole team's, not the page's. A team that does not exist, a team you are not (or no longer) a
    member of, and a request made with a team or service API key all answer the same 404
    `team_not_found`. A key that is a member's own personal key is the member.

    Args:
        name (str):
        state (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        tag (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | ScopeDeniedBody | TeamVmPage]
    """

    kwargs = _get_kwargs(
        name=name,
        state=state,
        limit=limit,
        cursor=cursor,
        tag=tag,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    state: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
) -> ApiError | CliTooOldBody | ScopeDeniedBody | TeamVmPage | None:
    """List a team's VMs

     The VMs attributed to the team, with the team's quota limits and current use, for a live member of
    the team (an administrator may list any team). The rows are in the stable `TeamVm` shape; every key
    is always present and a value that does not apply is `null`. `state`, `tag`, `limit` and `cursor`
    apply as for `GET /api/vms`: ordered by `name` ascending, `next_cursor` `null` on the last page, and
    a `Link: </api/teams/{name}/vms?cursor=...>; rel="next"` header while another page exists. The quota
    is the whole team's, not the page's. A team that does not exist, a team you are not (or no longer) a
    member of, and a request made with a team or service API key all answer the same 404
    `team_not_found`. A key that is a member's own personal key is the member.

    Args:
        name (str):
        state (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        tag (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | ScopeDeniedBody | TeamVmPage
    """

    return sync_detailed(
        name=name,
        client=client,
        state=state,
        limit=limit,
        cursor=cursor,
        tag=tag,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    state: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
) -> Response[ApiError | CliTooOldBody | ScopeDeniedBody | TeamVmPage]:
    """List a team's VMs

     The VMs attributed to the team, with the team's quota limits and current use, for a live member of
    the team (an administrator may list any team). The rows are in the stable `TeamVm` shape; every key
    is always present and a value that does not apply is `null`. `state`, `tag`, `limit` and `cursor`
    apply as for `GET /api/vms`: ordered by `name` ascending, `next_cursor` `null` on the last page, and
    a `Link: </api/teams/{name}/vms?cursor=...>; rel="next"` header while another page exists. The quota
    is the whole team's, not the page's. A team that does not exist, a team you are not (or no longer) a
    member of, and a request made with a team or service API key all answer the same 404
    `team_not_found`. A key that is a member's own personal key is the member.

    Args:
        name (str):
        state (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        tag (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | ScopeDeniedBody | TeamVmPage]
    """

    kwargs = _get_kwargs(
        name=name,
        state=state,
        limit=limit,
        cursor=cursor,
        tag=tag,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    state: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
) -> ApiError | CliTooOldBody | ScopeDeniedBody | TeamVmPage | None:
    """List a team's VMs

     The VMs attributed to the team, with the team's quota limits and current use, for a live member of
    the team (an administrator may list any team). The rows are in the stable `TeamVm` shape; every key
    is always present and a value that does not apply is `null`. `state`, `tag`, `limit` and `cursor`
    apply as for `GET /api/vms`: ordered by `name` ascending, `next_cursor` `null` on the last page, and
    a `Link: </api/teams/{name}/vms?cursor=...>; rel="next"` header while another page exists. The quota
    is the whole team's, not the page's. A team that does not exist, a team you are not (or no longer) a
    member of, and a request made with a team or service API key all answer the same 404
    `team_not_found`. A key that is a member's own personal key is the member.

    Args:
        name (str):
        state (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        tag (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | ScopeDeniedBody | TeamVmPage
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            state=state,
            limit=limit,
            cursor=cursor,
            tag=tag,
        )
    ).parsed
