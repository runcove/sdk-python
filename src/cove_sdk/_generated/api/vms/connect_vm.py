from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.connection_info import ConnectionInfo
from ...models.scope_denied_body import ScopeDeniedBody
from ...types import Response


def _get_kwargs(
    name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/vms/{name}/connect".format(
            name=quote(str(name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ScopeDeniedBody | CliTooOldBody | ConnectionInfo | None:
    if response.status_code == 200:
        response_200 = ConnectionInfo.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:

        def _parse_response_403(data: object) -> ApiError | ScopeDeniedBody:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_vm_connect_forbidden_response_type_0 = (
                    ScopeDeniedBody.from_dict(data)
                )

                return componentsschemas_vm_connect_forbidden_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_vm_connect_forbidden_response_type_1 = ApiError.from_dict(
                data
            )

            return componentsschemas_vm_connect_forbidden_response_type_1

        response_403 = _parse_response_403(response.json())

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
) -> Response[ApiError | ScopeDeniedBody | CliTooOldBody | ConnectionInfo]:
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
) -> Response[ApiError | ScopeDeniedBody | CliTooOldBody | ConnectionInfo]:
    """Mint an SSH connection ticket

     Mints a one-time Warpgate ticket for SSH access to the VM. Combine `ticket_secret` with
    `warpgate_host` / `warpgate_port` to connect; pin `warpgate_ssh_host_pubkey` before the first
    connection to avoid a TOFU prompt.

    The ticket opens a shell in the VM, so a key needs `vms:exec`, as it does for `POST
    /api/vms/{name}/exec`. To start, resume or wake a VM without connecting to it, use those calls,
    which need `vms:write`.

    Mint the ticket when you are about to connect: one not spent within 5 minutes of the mint is
    deleted, and the connect must be made again. A spent ticket expires 12 hours after the mint, and
    Warpgate then closes the session it opened, so a session lasts at most 12 hours. Revoking the
    caller's access to the VM (a share withdrawn, a team membership removed), revoking their sessions or
    offboarding them deletes their tickets, spent or not, and closes their sessions; signing out deletes
    only their unspent tickets, so a live session stays open. A connect is refused once access is
    revoked.

    A paused VM is resumed before the ticket is minted, for everybody who may connect. A `hibernated`
    one is woken only for a caller who may start and stop it; anyone else gets 403 `vm_access_denied`
    with a message that says whom to ask, and the VM stays hibernated. A wake restores the VM from its
    latest checkpoint and can take from seconds to a few minutes; the call answers once the VM is
    running. Concurrent connects to one VM start one wake, and a wake the caller stops waiting for still
    finishes. A hibernated VM whose owner is disabled (offboarded) is woken only for an administrator;
    anyone else gets 403 `user_disabled` with no `detail`, and the VM stays hibernated.

    An account with no user in the SSH gateway gets 403 `user_not_provisioned`: no ticket can be minted
    for it, and `POST /api/vms/{name}/exec` works without one. A team key or a service key never has
    such a user.

    A **409** issued seconds after `POST /api/vms` means the create is still claiming a pool VM: wait on
    `GET /api/vms/{name}/events` (or poll `GET /api/vms/{name}` until it leaves `creating`) and retry.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | ScopeDeniedBody | CliTooOldBody | ConnectionInfo]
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
) -> ApiError | ScopeDeniedBody | CliTooOldBody | ConnectionInfo | None:
    """Mint an SSH connection ticket

     Mints a one-time Warpgate ticket for SSH access to the VM. Combine `ticket_secret` with
    `warpgate_host` / `warpgate_port` to connect; pin `warpgate_ssh_host_pubkey` before the first
    connection to avoid a TOFU prompt.

    The ticket opens a shell in the VM, so a key needs `vms:exec`, as it does for `POST
    /api/vms/{name}/exec`. To start, resume or wake a VM without connecting to it, use those calls,
    which need `vms:write`.

    Mint the ticket when you are about to connect: one not spent within 5 minutes of the mint is
    deleted, and the connect must be made again. A spent ticket expires 12 hours after the mint, and
    Warpgate then closes the session it opened, so a session lasts at most 12 hours. Revoking the
    caller's access to the VM (a share withdrawn, a team membership removed), revoking their sessions or
    offboarding them deletes their tickets, spent or not, and closes their sessions; signing out deletes
    only their unspent tickets, so a live session stays open. A connect is refused once access is
    revoked.

    A paused VM is resumed before the ticket is minted, for everybody who may connect. A `hibernated`
    one is woken only for a caller who may start and stop it; anyone else gets 403 `vm_access_denied`
    with a message that says whom to ask, and the VM stays hibernated. A wake restores the VM from its
    latest checkpoint and can take from seconds to a few minutes; the call answers once the VM is
    running. Concurrent connects to one VM start one wake, and a wake the caller stops waiting for still
    finishes. A hibernated VM whose owner is disabled (offboarded) is woken only for an administrator;
    anyone else gets 403 `user_disabled` with no `detail`, and the VM stays hibernated.

    An account with no user in the SSH gateway gets 403 `user_not_provisioned`: no ticket can be minted
    for it, and `POST /api/vms/{name}/exec` works without one. A team key or a service key never has
    such a user.

    A **409** issued seconds after `POST /api/vms` means the create is still claiming a pool VM: wait on
    `GET /api/vms/{name}/events` (or poll `GET /api/vms/{name}` until it leaves `creating`) and retry.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | ScopeDeniedBody | CliTooOldBody | ConnectionInfo
    """

    return sync_detailed(
        name=name,
        client=client,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | ScopeDeniedBody | CliTooOldBody | ConnectionInfo]:
    """Mint an SSH connection ticket

     Mints a one-time Warpgate ticket for SSH access to the VM. Combine `ticket_secret` with
    `warpgate_host` / `warpgate_port` to connect; pin `warpgate_ssh_host_pubkey` before the first
    connection to avoid a TOFU prompt.

    The ticket opens a shell in the VM, so a key needs `vms:exec`, as it does for `POST
    /api/vms/{name}/exec`. To start, resume or wake a VM without connecting to it, use those calls,
    which need `vms:write`.

    Mint the ticket when you are about to connect: one not spent within 5 minutes of the mint is
    deleted, and the connect must be made again. A spent ticket expires 12 hours after the mint, and
    Warpgate then closes the session it opened, so a session lasts at most 12 hours. Revoking the
    caller's access to the VM (a share withdrawn, a team membership removed), revoking their sessions or
    offboarding them deletes their tickets, spent or not, and closes their sessions; signing out deletes
    only their unspent tickets, so a live session stays open. A connect is refused once access is
    revoked.

    A paused VM is resumed before the ticket is minted, for everybody who may connect. A `hibernated`
    one is woken only for a caller who may start and stop it; anyone else gets 403 `vm_access_denied`
    with a message that says whom to ask, and the VM stays hibernated. A wake restores the VM from its
    latest checkpoint and can take from seconds to a few minutes; the call answers once the VM is
    running. Concurrent connects to one VM start one wake, and a wake the caller stops waiting for still
    finishes. A hibernated VM whose owner is disabled (offboarded) is woken only for an administrator;
    anyone else gets 403 `user_disabled` with no `detail`, and the VM stays hibernated.

    An account with no user in the SSH gateway gets 403 `user_not_provisioned`: no ticket can be minted
    for it, and `POST /api/vms/{name}/exec` works without one. A team key or a service key never has
    such a user.

    A **409** issued seconds after `POST /api/vms` means the create is still claiming a pool VM: wait on
    `GET /api/vms/{name}/events` (or poll `GET /api/vms/{name}` until it leaves `creating`) and retry.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | ScopeDeniedBody | CliTooOldBody | ConnectionInfo]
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
) -> ApiError | ScopeDeniedBody | CliTooOldBody | ConnectionInfo | None:
    """Mint an SSH connection ticket

     Mints a one-time Warpgate ticket for SSH access to the VM. Combine `ticket_secret` with
    `warpgate_host` / `warpgate_port` to connect; pin `warpgate_ssh_host_pubkey` before the first
    connection to avoid a TOFU prompt.

    The ticket opens a shell in the VM, so a key needs `vms:exec`, as it does for `POST
    /api/vms/{name}/exec`. To start, resume or wake a VM without connecting to it, use those calls,
    which need `vms:write`.

    Mint the ticket when you are about to connect: one not spent within 5 minutes of the mint is
    deleted, and the connect must be made again. A spent ticket expires 12 hours after the mint, and
    Warpgate then closes the session it opened, so a session lasts at most 12 hours. Revoking the
    caller's access to the VM (a share withdrawn, a team membership removed), revoking their sessions or
    offboarding them deletes their tickets, spent or not, and closes their sessions; signing out deletes
    only their unspent tickets, so a live session stays open. A connect is refused once access is
    revoked.

    A paused VM is resumed before the ticket is minted, for everybody who may connect. A `hibernated`
    one is woken only for a caller who may start and stop it; anyone else gets 403 `vm_access_denied`
    with a message that says whom to ask, and the VM stays hibernated. A wake restores the VM from its
    latest checkpoint and can take from seconds to a few minutes; the call answers once the VM is
    running. Concurrent connects to one VM start one wake, and a wake the caller stops waiting for still
    finishes. A hibernated VM whose owner is disabled (offboarded) is woken only for an administrator;
    anyone else gets 403 `user_disabled` with no `detail`, and the VM stays hibernated.

    An account with no user in the SSH gateway gets 403 `user_not_provisioned`: no ticket can be minted
    for it, and `POST /api/vms/{name}/exec` works without one. A team key or a service key never has
    such a user.

    A **409** issued seconds after `POST /api/vms` means the create is still claiming a pool VM: wait on
    `GET /api/vms/{name}/events` (or poll `GET /api/vms/{name}` until it leaves `creating`) and retry.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | ScopeDeniedBody | CliTooOldBody | ConnectionInfo
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
        )
    ).parsed
