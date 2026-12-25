from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.save_saved_view_request import SaveSavedViewRequest
from ...models.saved_view import SavedView
from ...types import Response


def _get_kwargs(
    *,
    body: SaveSavedViewRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/me/saved-views",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | SavedView | None:
    if response.status_code == 200:
        response_200 = SavedView.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = SavedView.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = ApiError.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ApiError.from_dict(response.json())

        return response_422

    if response.status_code == 426:
        response_426 = CliTooOldBody.from_dict(response.json())

        return response_426

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | CliTooOldBody | SavedView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SaveSavedViewRequest,
) -> Response[ApiError | CliTooOldBody | SavedView]:
    """Save a view

     Saves filters under a name. A name the caller already has in the scope (ignoring case) keeps its
    view and id and has its filters replaced: **200**. A new name makes a view: **201**. At most 50
    views per scope; the 51st new name is 422 and nothing is stored. Served to the web app's session
    only.

    Args:
        body (SaveSavedViewRequest): Request body of `POST /api/me/saved-views`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | SavedView]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SaveSavedViewRequest,
) -> ApiError | CliTooOldBody | SavedView | None:
    """Save a view

     Saves filters under a name. A name the caller already has in the scope (ignoring case) keeps its
    view and id and has its filters replaced: **200**. A new name makes a view: **201**. At most 50
    views per scope; the 51st new name is 422 and nothing is stored. Served to the web app's session
    only.

    Args:
        body (SaveSavedViewRequest): Request body of `POST /api/me/saved-views`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | SavedView
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SaveSavedViewRequest,
) -> Response[ApiError | CliTooOldBody | SavedView]:
    """Save a view

     Saves filters under a name. A name the caller already has in the scope (ignoring case) keeps its
    view and id and has its filters replaced: **200**. A new name makes a view: **201**. At most 50
    views per scope; the 51st new name is 422 and nothing is stored. Served to the web app's session
    only.

    Args:
        body (SaveSavedViewRequest): Request body of `POST /api/me/saved-views`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | SavedView]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SaveSavedViewRequest,
) -> ApiError | CliTooOldBody | SavedView | None:
    """Save a view

     Saves filters under a name. A name the caller already has in the scope (ignoring case) keeps its
    view and id and has its filters replaced: **200**. A new name makes a view: **201**. At most 50
    views per scope; the 51st new name is 422 and nothing is stored. Served to the web app's session
    only.

    Args:
        body (SaveSavedViewRequest): Request body of `POST /api/me/saved-views`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | SavedView
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
