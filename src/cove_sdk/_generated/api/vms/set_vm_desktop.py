from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.scope_denied_body import ScopeDeniedBody
from ...models.set_vm_desktop_request import SetVmDesktopRequest
from ...models.vm_desktop import VmDesktop
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: SetVmDesktopRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/vms/{name}/desktop".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop | None:
    if response.status_code == 202:
        response_202 = VmDesktop.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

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
    body: SetVmDesktopRequest,
) -> Response[ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop]:
    """Switch the VM's desktop on or off

     Asks for the desktop to be switched on (`enabled: true`) or off. The answer is **202** with the
    status as it stands when the call returns (`starting` or `stopping` while the switch is still under
    way); read the status again to see it finish. Asking for the state the desktop is already in changes
    nothing and answers 202 as well.

    A VM with no desktop gets **409** `desktop_not_supported`. The caller needs the `vms:exec` scope
    (switching it on starts a session in the guest, as exec does) and the VM's SSH right; without the
    right the answer is the unknown-VM **404**.

    Args:
        name (str):
        body (SetVmDesktopRequest): `PUT /vms/{name}/desktop` request body: switch the desktop on
            or off.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop]
    """

    kwargs = _get_kwargs(
        name=name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetVmDesktopRequest,
) -> ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop | None:
    """Switch the VM's desktop on or off

     Asks for the desktop to be switched on (`enabled: true`) or off. The answer is **202** with the
    status as it stands when the call returns (`starting` or `stopping` while the switch is still under
    way); read the status again to see it finish. Asking for the state the desktop is already in changes
    nothing and answers 202 as well.

    A VM with no desktop gets **409** `desktop_not_supported`. The caller needs the `vms:exec` scope
    (switching it on starts a session in the guest, as exec does) and the VM's SSH right; without the
    right the answer is the unknown-VM **404**.

    Args:
        name (str):
        body (SetVmDesktopRequest): `PUT /vms/{name}/desktop` request body: switch the desktop on
            or off.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop
    """

    return sync_detailed(
        name=name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetVmDesktopRequest,
) -> Response[ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop]:
    """Switch the VM's desktop on or off

     Asks for the desktop to be switched on (`enabled: true`) or off. The answer is **202** with the
    status as it stands when the call returns (`starting` or `stopping` while the switch is still under
    way); read the status again to see it finish. Asking for the state the desktop is already in changes
    nothing and answers 202 as well.

    A VM with no desktop gets **409** `desktop_not_supported`. The caller needs the `vms:exec` scope
    (switching it on starts a session in the guest, as exec does) and the VM's SSH right; without the
    right the answer is the unknown-VM **404**.

    Args:
        name (str):
        body (SetVmDesktopRequest): `PUT /vms/{name}/desktop` request body: switch the desktop on
            or off.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop]
    """

    kwargs = _get_kwargs(
        name=name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetVmDesktopRequest,
) -> ApiError | CliTooOldBody | ScopeDeniedBody | VmDesktop | None:
    """Switch the VM's desktop on or off

     Asks for the desktop to be switched on (`enabled: true`) or off. The answer is **202** with the
    status as it stands when the call returns (`starting` or `stopping` while the switch is still under
    way); read the status again to see it finish. Asking for the state the desktop is already in changes
    nothing and answers 202 as well.

    A VM with no desktop gets **409** `desktop_not_supported`. The caller needs the `vms:exec` scope
    (switching it on starts a session in the guest, as exec does) and the VM's SSH right; without the
    right the answer is the unknown-VM **404**.

    Args:
        name (str):
        body (SetVmDesktopRequest): `PUT /vms/{name}/desktop` request body: switch the desktop on
            or off.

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
            body=body,
        )
    ).parsed
