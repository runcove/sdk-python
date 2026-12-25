from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.scope_denied_body import ScopeDeniedBody
from ...models.vm_desktop import VmDesktop
from ...types import Response


def _get_kwargs(
    name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/vms/{name}/desktop".format(
            name=quote(str(name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop | None:
    if response.status_code == 200:
        response_200 = VmDesktop.from_dict(response.json())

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
) -> Response[ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop]:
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
) -> Response[ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop]:
    """Get where the VM's desktop stands

     The desktop's state (`off`, `starting`, `on`, `stopping`, `failed`), why it failed when it did (a
    closed set, never text), who holds it (`none`, `person`, `returning`) and since when, whether the VM
    has raised its "needs a person" signal, and, while it is on, the VM's own address that opens it. No
    field names a person.

    A VM with no desktop gets **409** `desktop_not_supported`. The caller needs the VM's view right;
    without it the answer is the unknown-VM **404**.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop]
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
) -> ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop | None:
    """Get where the VM's desktop stands

     The desktop's state (`off`, `starting`, `on`, `stopping`, `failed`), why it failed when it did (a
    closed set, never text), who holds it (`none`, `person`, `returning`) and since when, whether the VM
    has raised its "needs a person" signal, and, while it is on, the VM's own address that opens it. No
    field names a person.

    A VM with no desktop gets **409** `desktop_not_supported`. The caller needs the VM's view right;
    without it the answer is the unknown-VM **404**.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop
    """

    return sync_detailed(
        name=name,
        client=client,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop]:
    """Get where the VM's desktop stands

     The desktop's state (`off`, `starting`, `on`, `stopping`, `failed`), why it failed when it did (a
    closed set, never text), who holds it (`none`, `person`, `returning`) and since when, whether the VM
    has raised its "needs a person" signal, and, while it is on, the VM's own address that opens it. No
    field names a person.

    A VM with no desktop gets **409** `desktop_not_supported`. The caller needs the VM's view right;
    without it the answer is the unknown-VM **404**.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop]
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
) -> ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop | None:
    """Get where the VM's desktop stands

     The desktop's state (`off`, `starting`, `on`, `stopping`, `failed`), why it failed when it did (a
    closed set, never text), who holds it (`none`, `person`, `returning`) and since when, whether the VM
    has raised its "needs a person" signal, and, while it is on, the VM's own address that opens it. No
    field names a person.

    A VM with no desktop gets **409** `desktop_not_supported`. The caller needs the VM's view right;
    without it the answer is the unknown-VM **404**.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
        )
    ).parsed
