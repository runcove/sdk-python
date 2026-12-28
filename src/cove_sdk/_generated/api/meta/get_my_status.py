from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.scope_denied_body import ScopeDeniedBody
from ...models.your_cove import YourCove
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/me/status",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | ScopeDeniedBody | YourCove | None:
    if response.status_code == 200:
        response_200 = YourCove.from_dict(response.json())

        return response_200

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
) -> Response[ApiError | CliTooOldBody | ScopeDeniedBody | YourCove]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | CliTooOldBody | ScopeDeniedBody | YourCove]:
    """Whether what you need of Cove works

     Five things a person needs of Cove, always in this order: `signing_in`, `reaching` (their VMs),
    `running` (how those are), `creating` (whether a new one would find room) and `pausing`. Each has a
    `state` and one sentence; `title` and `lead` are what they come to.

    `says` is a sentence to show as it is. Where it is about VMs it holds `{vms}` and their names are in
    `vms`, at most three, so a client can make each a link. The names are the caller's own VMs', chosen
    by people: show them as text, and strip control characters before writing them to a terminal.

    It speaks only of the caller, and says the same to an administrator. `unknown` means that Cove can't
    tell just now; it is never told as `ok`. The state is read at most every 15 seconds (`creating`:
    30), and `read_at` says when.

    Only a person has a status: a team's or a service's key, a CI sign-in and a VM's own token get 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | ScopeDeniedBody | YourCove]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | CliTooOldBody | ScopeDeniedBody | YourCove | None:
    """Whether what you need of Cove works

     Five things a person needs of Cove, always in this order: `signing_in`, `reaching` (their VMs),
    `running` (how those are), `creating` (whether a new one would find room) and `pausing`. Each has a
    `state` and one sentence; `title` and `lead` are what they come to.

    `says` is a sentence to show as it is. Where it is about VMs it holds `{vms}` and their names are in
    `vms`, at most three, so a client can make each a link. The names are the caller's own VMs', chosen
    by people: show them as text, and strip control characters before writing them to a terminal.

    It speaks only of the caller, and says the same to an administrator. `unknown` means that Cove can't
    tell just now; it is never told as `ok`. The state is read at most every 15 seconds (`creating`:
    30), and `read_at` says when.

    Only a person has a status: a team's or a service's key, a CI sign-in and a VM's own token get 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | ScopeDeniedBody | YourCove
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | CliTooOldBody | ScopeDeniedBody | YourCove]:
    """Whether what you need of Cove works

     Five things a person needs of Cove, always in this order: `signing_in`, `reaching` (their VMs),
    `running` (how those are), `creating` (whether a new one would find room) and `pausing`. Each has a
    `state` and one sentence; `title` and `lead` are what they come to.

    `says` is a sentence to show as it is. Where it is about VMs it holds `{vms}` and their names are in
    `vms`, at most three, so a client can make each a link. The names are the caller's own VMs', chosen
    by people: show them as text, and strip control characters before writing them to a terminal.

    It speaks only of the caller, and says the same to an administrator. `unknown` means that Cove can't
    tell just now; it is never told as `ok`. The state is read at most every 15 seconds (`creating`:
    30), and `read_at` says when.

    Only a person has a status: a team's or a service's key, a CI sign-in and a VM's own token get 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | ScopeDeniedBody | YourCove]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | CliTooOldBody | ScopeDeniedBody | YourCove | None:
    """Whether what you need of Cove works

     Five things a person needs of Cove, always in this order: `signing_in`, `reaching` (their VMs),
    `running` (how those are), `creating` (whether a new one would find room) and `pausing`. Each has a
    `state` and one sentence; `title` and `lead` are what they come to.

    `says` is a sentence to show as it is. Where it is about VMs it holds `{vms}` and their names are in
    `vms`, at most three, so a client can make each a link. The names are the caller's own VMs', chosen
    by people: show them as text, and strip control characters before writing them to a terminal.

    It speaks only of the caller, and says the same to an administrator. `unknown` means that Cove can't
    tell just now; it is never told as `ok`. The state is read at most every 15 seconds (`creating`:
    30), and `read_at` says when.

    Only a person has a status: a team's or a service's key, a CI sign-in and a VM's own token get 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | ScopeDeniedBody | YourCove
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
