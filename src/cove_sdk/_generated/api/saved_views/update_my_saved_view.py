from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.saved_view import SavedView
from ...models.update_saved_view_request import UpdateSavedViewRequest
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: UpdateSavedViewRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/me/saved-views/{id}".format(
            id=quote(str(id), safe=""),
        ),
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
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSavedViewRequest,
) -> Response[ApiError | CliTooOldBody | SavedView]:
    """Rename a view or change its filters

     Changes a view's `name`, its `query`, or both; at least one is required. A name the caller already
    uses on another view is 422. Another person's view, or none, is 404. Served to the web app's session
    only.

    Args:
        id (str):
        body (UpdateSavedViewRequest): Request body of `PATCH /api/me/saved-views/{id}`: at least
            one field.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | SavedView]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSavedViewRequest,
) -> ApiError | CliTooOldBody | SavedView | None:
    """Rename a view or change its filters

     Changes a view's `name`, its `query`, or both; at least one is required. A name the caller already
    uses on another view is 422. Another person's view, or none, is 404. Served to the web app's session
    only.

    Args:
        id (str):
        body (UpdateSavedViewRequest): Request body of `PATCH /api/me/saved-views/{id}`: at least
            one field.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | SavedView
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSavedViewRequest,
) -> Response[ApiError | CliTooOldBody | SavedView]:
    """Rename a view or change its filters

     Changes a view's `name`, its `query`, or both; at least one is required. A name the caller already
    uses on another view is 422. Another person's view, or none, is 404. Served to the web app's session
    only.

    Args:
        id (str):
        body (UpdateSavedViewRequest): Request body of `PATCH /api/me/saved-views/{id}`: at least
            one field.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | SavedView]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSavedViewRequest,
) -> ApiError | CliTooOldBody | SavedView | None:
    """Rename a view or change its filters

     Changes a view's `name`, its `query`, or both; at least one is required. A name the caller already
    uses on another view is 422. Another person's view, or none, is 404. Served to the web app's session
    only.

    Args:
        id (str):
        body (UpdateSavedViewRequest): Request body of `PATCH /api/me/saved-views/{id}`: at least
            one field.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | SavedView
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
