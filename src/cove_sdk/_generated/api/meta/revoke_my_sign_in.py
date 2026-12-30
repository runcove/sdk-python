from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...types import Response


def _get_kwargs(
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/me/signins/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ApiError | CliTooOldBody | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
) -> Response[Any | ApiError | CliTooOldBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | ApiError | CliTooOldBody]:
    """Revoke one of the caller's sign-ins

     Revokes the sign-in and every token it holds; a cove CLI sign-in's tickets are deleted at the
    gateway, which closes what it has open with Cove. SSH sessions already open keep running. The
    current sign-in may be revoked too. Another person's sign-in answers 404, identically to a missing
    one, as does an MCP connected app (`/api/me/connected-apps` revokes those). Each revoke writes a
    `connected_app.revoked` audit row naming who revoked it. Not mounted on the external bearer
    listener.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | CliTooOldBody]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | ApiError | CliTooOldBody | None:
    """Revoke one of the caller's sign-ins

     Revokes the sign-in and every token it holds; a cove CLI sign-in's tickets are deleted at the
    gateway, which closes what it has open with Cove. SSH sessions already open keep running. The
    current sign-in may be revoked too. Another person's sign-in answers 404, identically to a missing
    one, as does an MCP connected app (`/api/me/connected-apps` revokes those). Each revoke writes a
    `connected_app.revoked` audit row naming who revoked it. Not mounted on the external bearer
    listener.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | CliTooOldBody
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | ApiError | CliTooOldBody]:
    """Revoke one of the caller's sign-ins

     Revokes the sign-in and every token it holds; a cove CLI sign-in's tickets are deleted at the
    gateway, which closes what it has open with Cove. SSH sessions already open keep running. The
    current sign-in may be revoked too. Another person's sign-in answers 404, identically to a missing
    one, as does an MCP connected app (`/api/me/connected-apps` revokes those). Each revoke writes a
    `connected_app.revoked` audit row naming who revoked it. Not mounted on the external bearer
    listener.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | CliTooOldBody]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | ApiError | CliTooOldBody | None:
    """Revoke one of the caller's sign-ins

     Revokes the sign-in and every token it holds; a cove CLI sign-in's tickets are deleted at the
    gateway, which closes what it has open with Cove. SSH sessions already open keep running. The
    current sign-in may be revoked too. Another person's sign-in answers 404, identically to a missing
    one, as does an MCP connected app (`/api/me/connected-apps` revokes those). Each revoke writes a
    `connected_app.revoked` audit row naming who revoked it. Not mounted on the external bearer
    listener.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | CliTooOldBody
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
