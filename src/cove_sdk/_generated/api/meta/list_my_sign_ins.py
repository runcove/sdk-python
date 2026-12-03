from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.sign_in_summary import SignInSummary
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/me/signins",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | list[SignInSummary] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = SignInSummary.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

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
) -> Response[ApiError | CliTooOldBody | list[SignInSummary]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | CliTooOldBody | list[SignInSummary]]:
    """Caller's sign-ins

     The caller's live sign-ins, newest first: their own cove CLI on each machine (`kind: cli`), and each
    agent they approved (`kind: agent`, with its role and limit). Each carries when it was made and last
    used, when it ends if unused (`expires_at`, renewed by use) and when it ends whatever happens
    (`hard_expires_at`). A team key, a service key or an agent's sign-in gets 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | list[SignInSummary]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | CliTooOldBody | list[SignInSummary] | None:
    """Caller's sign-ins

     The caller's live sign-ins, newest first: their own cove CLI on each machine (`kind: cli`), and each
    agent they approved (`kind: agent`, with its role and limit). Each carries when it was made and last
    used, when it ends if unused (`expires_at`, renewed by use) and when it ends whatever happens
    (`hard_expires_at`). A team key, a service key or an agent's sign-in gets 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | list[SignInSummary]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | CliTooOldBody | list[SignInSummary]]:
    """Caller's sign-ins

     The caller's live sign-ins, newest first: their own cove CLI on each machine (`kind: cli`), and each
    agent they approved (`kind: agent`, with its role and limit). Each carries when it was made and last
    used, when it ends if unused (`expires_at`, renewed by use) and when it ends whatever happens
    (`hard_expires_at`). A team key, a service key or an agent's sign-in gets 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | list[SignInSummary]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | CliTooOldBody | list[SignInSummary] | None:
    """Caller's sign-ins

     The caller's live sign-ins, newest first: their own cove CLI on each machine (`kind: cli`), and each
    agent they approved (`kind: agent`, with its role and limit). Each carries when it was made and last
    used, when it ends if unused (`expires_at`, renewed by use) and when it ends whatever happens
    (`hard_expires_at`). A team key, a service key or an agent's sign-in gets 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | list[SignInSummary]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
