from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.sign_out_everywhere_result import SignOutEverywhereResult
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/me/signins/revoke-all",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | SignOutEverywhereResult | None:
    if response.status_code == 200:
        response_200 = SignOutEverywhereResult.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = ApiError.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | CliTooOldBody | SignOutEverywhereResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | CliTooOldBody | SignOutEverywhereResult]:
    """Sign out everywhere

     Revokes every cove CLI and agent sign-in the caller has, the one making the request included, and
    deletes at the gateway their CLI tickets and every ticket a browser sign-in made for the CLI. MCP
    connected apps are left alone. Each revoke writes a `connected_app.revoked` audit row. Not mounted
    on the external bearer listener.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | SignOutEverywhereResult]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | CliTooOldBody | SignOutEverywhereResult | None:
    """Sign out everywhere

     Revokes every cove CLI and agent sign-in the caller has, the one making the request included, and
    deletes at the gateway their CLI tickets and every ticket a browser sign-in made for the CLI. MCP
    connected apps are left alone. Each revoke writes a `connected_app.revoked` audit row. Not mounted
    on the external bearer listener.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | SignOutEverywhereResult
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | CliTooOldBody | SignOutEverywhereResult]:
    """Sign out everywhere

     Revokes every cove CLI and agent sign-in the caller has, the one making the request included, and
    deletes at the gateway their CLI tickets and every ticket a browser sign-in made for the CLI. MCP
    connected apps are left alone. Each revoke writes a `connected_app.revoked` audit row. Not mounted
    on the external bearer listener.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | SignOutEverywhereResult]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | CliTooOldBody | SignOutEverywhereResult | None:
    """Sign out everywhere

     Revokes every cove CLI and agent sign-in the caller has, the one making the request included, and
    deletes at the gateway their CLI tickets and every ticket a browser sign-in made for the CLI. MCP
    connected apps are left alone. Each revoke writes a `connected_app.revoked` audit row. Not mounted
    on the external bearer listener.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | SignOutEverywhereResult
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
