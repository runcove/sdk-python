from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.scope_denied_body import ScopeDeniedBody
from ...types import Response


def _get_kwargs(
    name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/vms/{name}/recover".format(
            name=quote(str(name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ApiError | CliTooOldBody | ScopeDeniedBody | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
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

    if response.status_code == 409:
        response_409 = ApiError.from_dict(response.json())

        return response_409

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
) -> Response[Any | ApiError | CliTooOldBody | ScopeDeniedBody]:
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
) -> Response[Any | ApiError | CliTooOldBody | ScopeDeniedBody]:
    """Recover a failed VM to stopped

     Moves a `failed` VM to `stopped`, so `POST /api/vms/{name}/start` can boot it again from its disk. A
    daemon restart keeps a failed VM's disk for this. Refused with **409** when the VM is not failed, is
    an unclaimed pool member, its hypervisor process may still be running, its disk is missing (delete
    it instead), its saved memory came from another server and has not been used yet, or its maximum
    lifetime is over, since Cove would delete it soon after (set a longer one, or none, first). A VM
    whose address was released when it failed is given a new one. The recovery does not start the VM's
    delete-on-stop rule; its expiry still applies.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | CliTooOldBody | ScopeDeniedBody]
    """

    kwargs = _get_kwargs(
        name=name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | ApiError | CliTooOldBody | ScopeDeniedBody | None:
    """Recover a failed VM to stopped

     Moves a `failed` VM to `stopped`, so `POST /api/vms/{name}/start` can boot it again from its disk. A
    daemon restart keeps a failed VM's disk for this. Refused with **409** when the VM is not failed, is
    an unclaimed pool member, its hypervisor process may still be running, its disk is missing (delete
    it instead), its saved memory came from another server and has not been used yet, or its maximum
    lifetime is over, since Cove would delete it soon after (set a longer one, or none, first). A VM
    whose address was released when it failed is given a new one. The recovery does not start the VM's
    delete-on-stop rule; its expiry still applies.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | CliTooOldBody | ScopeDeniedBody
    """

    return sync_detailed(
        name=name,
        client=client,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | ApiError | CliTooOldBody | ScopeDeniedBody]:
    """Recover a failed VM to stopped

     Moves a `failed` VM to `stopped`, so `POST /api/vms/{name}/start` can boot it again from its disk. A
    daemon restart keeps a failed VM's disk for this. Refused with **409** when the VM is not failed, is
    an unclaimed pool member, its hypervisor process may still be running, its disk is missing (delete
    it instead), its saved memory came from another server and has not been used yet, or its maximum
    lifetime is over, since Cove would delete it soon after (set a longer one, or none, first). A VM
    whose address was released when it failed is given a new one. The recovery does not start the VM's
    delete-on-stop rule; its expiry still applies.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | CliTooOldBody | ScopeDeniedBody]
    """

    kwargs = _get_kwargs(
        name=name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | ApiError | CliTooOldBody | ScopeDeniedBody | None:
    """Recover a failed VM to stopped

     Moves a `failed` VM to `stopped`, so `POST /api/vms/{name}/start` can boot it again from its disk. A
    daemon restart keeps a failed VM's disk for this. Refused with **409** when the VM is not failed, is
    an unclaimed pool member, its hypervisor process may still be running, its disk is missing (delete
    it instead), its saved memory came from another server and has not been used yet, or its maximum
    lifetime is over, since Cove would delete it soon after (set a longer one, or none, first). A VM
    whose address was released when it failed is given a new one. The recovery does not start the VM's
    delete-on-stop rule; its expiry still applies.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | CliTooOldBody | ScopeDeniedBody
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
        )
    ).parsed
