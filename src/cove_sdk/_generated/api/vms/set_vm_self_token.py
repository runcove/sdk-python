from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.set_vm_self_token_request import SetVmSelfTokenRequest
from ...models.vm_self_token import VmSelfToken
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: SetVmSelfTokenRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/vms/{name}/self-token".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | VmSelfToken | None:
    if response.status_code == 200:
        response_200 = VmSelfToken.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiError.from_dict(response.json())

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
) -> Response[ApiError | CliTooOldBody | VmSelfToken]:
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
    body: SetVmSelfTokenRequest,
) -> Response[ApiError | CliTooOldBody | VmSelfToken]:
    """Switch the VM's own token on or off

     Off by default, because anyone with view or ssh access to the VM can read the token. On, the host
    makes a token bound to this VM and pushes it into the guest whenever the VM is up (a fresh one each
    time it starts, wakes, resumes or reboots). It may describe its own VM, take and list its
    checkpoints, and stop or hibernate it, from the VM's own network address only, and is revoked when
    the VM stops, hibernates or is deleted. Off, the token is revoked at once and removed from the
    guest. A clone of a VM with its token on has it on too, with a fresh token of its own, never a copy
    of the parent's. Only the VM's owner switches it on, and anyone with the VM's secrets permission
    switches it off; an agent's sign-in and a VM's own token are refused.

    Args:
        name (str):
        body (SetVmSelfTokenRequest): `PUT /vms/{name}/self-token` request body: switch the VM's
            own token on
            or off.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | VmSelfToken]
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
    body: SetVmSelfTokenRequest,
) -> ApiError | CliTooOldBody | VmSelfToken | None:
    """Switch the VM's own token on or off

     Off by default, because anyone with view or ssh access to the VM can read the token. On, the host
    makes a token bound to this VM and pushes it into the guest whenever the VM is up (a fresh one each
    time it starts, wakes, resumes or reboots). It may describe its own VM, take and list its
    checkpoints, and stop or hibernate it, from the VM's own network address only, and is revoked when
    the VM stops, hibernates or is deleted. Off, the token is revoked at once and removed from the
    guest. A clone of a VM with its token on has it on too, with a fresh token of its own, never a copy
    of the parent's. Only the VM's owner switches it on, and anyone with the VM's secrets permission
    switches it off; an agent's sign-in and a VM's own token are refused.

    Args:
        name (str):
        body (SetVmSelfTokenRequest): `PUT /vms/{name}/self-token` request body: switch the VM's
            own token on
            or off.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | VmSelfToken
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
    body: SetVmSelfTokenRequest,
) -> Response[ApiError | CliTooOldBody | VmSelfToken]:
    """Switch the VM's own token on or off

     Off by default, because anyone with view or ssh access to the VM can read the token. On, the host
    makes a token bound to this VM and pushes it into the guest whenever the VM is up (a fresh one each
    time it starts, wakes, resumes or reboots). It may describe its own VM, take and list its
    checkpoints, and stop or hibernate it, from the VM's own network address only, and is revoked when
    the VM stops, hibernates or is deleted. Off, the token is revoked at once and removed from the
    guest. A clone of a VM with its token on has it on too, with a fresh token of its own, never a copy
    of the parent's. Only the VM's owner switches it on, and anyone with the VM's secrets permission
    switches it off; an agent's sign-in and a VM's own token are refused.

    Args:
        name (str):
        body (SetVmSelfTokenRequest): `PUT /vms/{name}/self-token` request body: switch the VM's
            own token on
            or off.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | VmSelfToken]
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
    body: SetVmSelfTokenRequest,
) -> ApiError | CliTooOldBody | VmSelfToken | None:
    """Switch the VM's own token on or off

     Off by default, because anyone with view or ssh access to the VM can read the token. On, the host
    makes a token bound to this VM and pushes it into the guest whenever the VM is up (a fresh one each
    time it starts, wakes, resumes or reboots). It may describe its own VM, take and list its
    checkpoints, and stop or hibernate it, from the VM's own network address only, and is revoked when
    the VM stops, hibernates or is deleted. Off, the token is revoked at once and removed from the
    guest. A clone of a VM with its token on has it on too, with a fresh token of its own, never a copy
    of the parent's. Only the VM's owner switches it on, and anyone with the VM's secrets permission
    switches it off; an agent's sign-in and a VM's own token are refused.

    Args:
        name (str):
        body (SetVmSelfTokenRequest): `PUT /vms/{name}/self-token` request body: switch the VM's
            own token on
            or off.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | VmSelfToken
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
        )
    ).parsed
