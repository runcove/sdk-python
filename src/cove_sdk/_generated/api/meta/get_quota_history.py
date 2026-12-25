from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.quota_history import QuotaHistory
from ...models.quota_history_scope import QuotaHistoryScope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    scope: QuotaHistoryScope,
    id: str,
    days: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_scope = scope.value
    params["scope"] = json_scope

    params["id"] = id

    params["days"] = days

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/quotas/history",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | QuotaHistory | None:
    if response.status_code == 200:
        response_200 = QuotaHistory.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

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
) -> Response[ApiError | CliTooOldBody | QuotaHistory]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    scope: QuotaHistoryScope,
    id: str,
    days: int | Unset = UNSET,
) -> Response[ApiError | CliTooOldBody | QuotaHistory]:
    """Read a quota's history

     One quota's highest memory and disk use on each UTC day of the last 30 or 90 days (today included),
    each with its limit when that peak was first reached, oldest first, and every change to the quota's
    limits in the window. A day with no sample has no row. `history_since` is the first day held for the
    quota (history is kept 90 days), so a chart can say how far back it reaches. `changed_by` is shown
    to an administrator and on the reader's own changes, and left out otherwise.

    Whoever may read the quota today may read its history: a person their own quota (`scope=user`, `id`
    their username) and the quota of each team they act in (`scope=team`, `id` the team id), a team key
    or team-bound service key its own team, and an administrator any quota. Anyone else, an agent's
    sign-in included, gets the same 404 an unknown user (`resource_not_found`) or team
    (`team_not_found`) gets. Served from API version 15.

    Args:
        scope (QuotaHistoryScope): Whose quota a history read is about: a person's own envelope
            (named by
            username) or a team's (named by team id).
        id (str):
        days (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | QuotaHistory]
    """

    kwargs = _get_kwargs(
        scope=scope,
        id=id,
        days=days,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    scope: QuotaHistoryScope,
    id: str,
    days: int | Unset = UNSET,
) -> ApiError | CliTooOldBody | QuotaHistory | None:
    """Read a quota's history

     One quota's highest memory and disk use on each UTC day of the last 30 or 90 days (today included),
    each with its limit when that peak was first reached, oldest first, and every change to the quota's
    limits in the window. A day with no sample has no row. `history_since` is the first day held for the
    quota (history is kept 90 days), so a chart can say how far back it reaches. `changed_by` is shown
    to an administrator and on the reader's own changes, and left out otherwise.

    Whoever may read the quota today may read its history: a person their own quota (`scope=user`, `id`
    their username) and the quota of each team they act in (`scope=team`, `id` the team id), a team key
    or team-bound service key its own team, and an administrator any quota. Anyone else, an agent's
    sign-in included, gets the same 404 an unknown user (`resource_not_found`) or team
    (`team_not_found`) gets. Served from API version 15.

    Args:
        scope (QuotaHistoryScope): Whose quota a history read is about: a person's own envelope
            (named by
            username) or a team's (named by team id).
        id (str):
        days (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | QuotaHistory
    """

    return sync_detailed(
        client=client,
        scope=scope,
        id=id,
        days=days,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    scope: QuotaHistoryScope,
    id: str,
    days: int | Unset = UNSET,
) -> Response[ApiError | CliTooOldBody | QuotaHistory]:
    """Read a quota's history

     One quota's highest memory and disk use on each UTC day of the last 30 or 90 days (today included),
    each with its limit when that peak was first reached, oldest first, and every change to the quota's
    limits in the window. A day with no sample has no row. `history_since` is the first day held for the
    quota (history is kept 90 days), so a chart can say how far back it reaches. `changed_by` is shown
    to an administrator and on the reader's own changes, and left out otherwise.

    Whoever may read the quota today may read its history: a person their own quota (`scope=user`, `id`
    their username) and the quota of each team they act in (`scope=team`, `id` the team id), a team key
    or team-bound service key its own team, and an administrator any quota. Anyone else, an agent's
    sign-in included, gets the same 404 an unknown user (`resource_not_found`) or team
    (`team_not_found`) gets. Served from API version 15.

    Args:
        scope (QuotaHistoryScope): Whose quota a history read is about: a person's own envelope
            (named by
            username) or a team's (named by team id).
        id (str):
        days (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | QuotaHistory]
    """

    kwargs = _get_kwargs(
        scope=scope,
        id=id,
        days=days,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    scope: QuotaHistoryScope,
    id: str,
    days: int | Unset = UNSET,
) -> ApiError | CliTooOldBody | QuotaHistory | None:
    """Read a quota's history

     One quota's highest memory and disk use on each UTC day of the last 30 or 90 days (today included),
    each with its limit when that peak was first reached, oldest first, and every change to the quota's
    limits in the window. A day with no sample has no row. `history_since` is the first day held for the
    quota (history is kept 90 days), so a chart can say how far back it reaches. `changed_by` is shown
    to an administrator and on the reader's own changes, and left out otherwise.

    Whoever may read the quota today may read its history: a person their own quota (`scope=user`, `id`
    their username) and the quota of each team they act in (`scope=team`, `id` the team id), a team key
    or team-bound service key its own team, and an administrator any quota. Anyone else, an agent's
    sign-in included, gets the same 404 an unknown user (`resource_not_found`) or team
    (`team_not_found`) gets. Served from API version 15.

    Args:
        scope (QuotaHistoryScope): Whose quota a history read is about: a person's own envelope
            (named by
            username) or a team's (named by team id).
        id (str):
        days (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | QuotaHistory
    """

    return (
        await asyncio_detailed(
            client=client,
            scope=scope,
            id=id,
            days=days,
        )
    ).parsed
