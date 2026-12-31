from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.open_vm_move import OpenVmMove
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/admin/moves",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | list[OpenVmMove] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = OpenVmMove.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiError.from_dict(response.json())

        return response_403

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
) -> Response[ApiError | CliTooOldBody | list[OpenVmMove]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | CliTooOldBody | list[OpenVmMove]]:
    """List the open moves of VMs between hosts

     Every move of a VM to another host that is neither finished nor cancelled, the oldest first: the
    step it is at, when and by whom it was started, why it stopped and what to do about it. A move that
    runs right now has `running: true` and nothing to do. At `pointed` the VM can be used, and only the
    old host's clean-up is left.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | list[OpenVmMove]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | CliTooOldBody | list[OpenVmMove] | None:
    """List the open moves of VMs between hosts

     Every move of a VM to another host that is neither finished nor cancelled, the oldest first: the
    step it is at, when and by whom it was started, why it stopped and what to do about it. A move that
    runs right now has `running: true` and nothing to do. At `pointed` the VM can be used, and only the
    old host's clean-up is left.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | list[OpenVmMove]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | CliTooOldBody | list[OpenVmMove]]:
    """List the open moves of VMs between hosts

     Every move of a VM to another host that is neither finished nor cancelled, the oldest first: the
    step it is at, when and by whom it was started, why it stopped and what to do about it. A move that
    runs right now has `running: true` and nothing to do. At `pointed` the VM can be used, and only the
    old host's clean-up is left.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | list[OpenVmMove]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | CliTooOldBody | list[OpenVmMove] | None:
    """List the open moves of VMs between hosts

     Every move of a VM to another host that is neither finished nor cancelled, the oldest first: the
    step it is at, when and by whom it was started, why it stopped and what to do about it. A move that
    runs right now has `running: true` and nothing to do. At `pointed` the VM can be used, and only the
    old host's clean-up is left.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | list[OpenVmMove]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
