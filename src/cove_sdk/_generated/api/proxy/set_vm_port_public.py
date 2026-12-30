from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.port_not_primary_body import PortNotPrimaryBody
from ...models.scope_denied_body import ScopeDeniedBody
from ...models.set_port_public_response import SetPortPublicResponse
from ...models.set_public_request import SetPublicRequest
from ...types import Response


def _get_kwargs(
    name: str,
    port: int,
    *,
    body: SetPublicRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/vms/{name}/ports/{port}/public".format(
            name=quote(str(name), safe=""),
            port=quote(str(port), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ApiError
    | CliTooOldBody
    | PortNotPrimaryBody
    | ScopeDeniedBody
    | SetPortPublicResponse
    | None
):
    if response.status_code == 200:
        response_200 = SetPortPublicResponse.from_dict(response.json())

        return response_200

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

    if response.status_code == 422:
        response_422 = PortNotPrimaryBody.from_dict(response.json())

        return response_422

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
) -> Response[
    ApiError
    | CliTooOldBody
    | PortNotPrimaryBody
    | ScopeDeniedBody
    | SetPortPublicResponse
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    name: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: SetPublicRequest,
) -> Response[
    ApiError
    | CliTooOldBody
    | PortNotPrimaryBody
    | ScopeDeniedBody
    | SetPortPublicResponse
]:
    """Toggle public (unauthenticated) access on the primary port

     Sets or clears unauthenticated public access on a port. At most one port per VM may be public at a
    time, and only the primary port is eligible — this is the mechanism a public URL comes from,
    distinct from an invite link (a time-limited, per-request URL any port can mint, not gated on this
    flag). Setting `public: false` always succeeds, on any port.

    Port 80 is where a desktop's viewer listens, with no password of its own, so making it public on a
    VM whose guest has the desktop (cove asks the guest for its desktop marker, whatever the image is
    called) is refused with **422** `port_not_allowed` unless the body carries `allow_desktop: true` and
    the caller also holds the shell right (a desktop is a shell as the desktop user), and an API key
    also holds `vms:exec`; without them the flag changes nothing. The override applies only while no
    desktop session is running: while the VM's desktop is starting, on, stopping or failed, making port
    80 public is refused with the same 422 whatever `allow_desktop` says, since publishing it would hand
    the live session to anyone with the link. On a running VM whose desktop's viewer uses port 80 itself
    (an older image) it is refused whether the desktop is on or off; where the viewer has a port of its
    own, port 80 is yours and needs no flag. Cove asks the running VM itself rather than trusting its
    record (an agent inside may have started the desktop), and refuses too when it cannot confirm the
    desktop is off: the guest does not answer, or the VM is paused or hibernated and cannot be asked. A
    used override is audited (`vm.port.desktop_public_allowed`, naming the caller and the VM). A repeat
    of `public: true` on a port that is already public changes nothing. Other ports and other images are
    unaffected. Port 5900 (VNC) is never accepted on any port route, and a create asking for it is
    refused with the same 422 before it is accepted.

    Returns **422** `port_not_primary` when setting `public: true` on a non-primary port — the body is
    an `ApiError` envelope with two extra fields not modeled in the schema: `port` (the port attempted)
    and `primary_port` (the VM's actual primary). A VM that does not exist, or is not visible to the
    caller, returns 404 (existence non-leak).

    Args:
        name (str):
        port (int):
        body (SetPublicRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | PortNotPrimaryBody | ScopeDeniedBody | SetPortPublicResponse]
    """

    kwargs = _get_kwargs(
        name=name,
        port=port,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    name: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: SetPublicRequest,
) -> (
    ApiError
    | CliTooOldBody
    | PortNotPrimaryBody
    | ScopeDeniedBody
    | SetPortPublicResponse
    | None
):
    """Toggle public (unauthenticated) access on the primary port

     Sets or clears unauthenticated public access on a port. At most one port per VM may be public at a
    time, and only the primary port is eligible — this is the mechanism a public URL comes from,
    distinct from an invite link (a time-limited, per-request URL any port can mint, not gated on this
    flag). Setting `public: false` always succeeds, on any port.

    Port 80 is where a desktop's viewer listens, with no password of its own, so making it public on a
    VM whose guest has the desktop (cove asks the guest for its desktop marker, whatever the image is
    called) is refused with **422** `port_not_allowed` unless the body carries `allow_desktop: true` and
    the caller also holds the shell right (a desktop is a shell as the desktop user), and an API key
    also holds `vms:exec`; without them the flag changes nothing. The override applies only while no
    desktop session is running: while the VM's desktop is starting, on, stopping or failed, making port
    80 public is refused with the same 422 whatever `allow_desktop` says, since publishing it would hand
    the live session to anyone with the link. On a running VM whose desktop's viewer uses port 80 itself
    (an older image) it is refused whether the desktop is on or off; where the viewer has a port of its
    own, port 80 is yours and needs no flag. Cove asks the running VM itself rather than trusting its
    record (an agent inside may have started the desktop), and refuses too when it cannot confirm the
    desktop is off: the guest does not answer, or the VM is paused or hibernated and cannot be asked. A
    used override is audited (`vm.port.desktop_public_allowed`, naming the caller and the VM). A repeat
    of `public: true` on a port that is already public changes nothing. Other ports and other images are
    unaffected. Port 5900 (VNC) is never accepted on any port route, and a create asking for it is
    refused with the same 422 before it is accepted.

    Returns **422** `port_not_primary` when setting `public: true` on a non-primary port — the body is
    an `ApiError` envelope with two extra fields not modeled in the schema: `port` (the port attempted)
    and `primary_port` (the VM's actual primary). A VM that does not exist, or is not visible to the
    caller, returns 404 (existence non-leak).

    Args:
        name (str):
        port (int):
        body (SetPublicRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | PortNotPrimaryBody | ScopeDeniedBody | SetPortPublicResponse
    """

    return sync_detailed(
        name=name,
        port=port,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    name: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: SetPublicRequest,
) -> Response[
    ApiError
    | CliTooOldBody
    | PortNotPrimaryBody
    | ScopeDeniedBody
    | SetPortPublicResponse
]:
    """Toggle public (unauthenticated) access on the primary port

     Sets or clears unauthenticated public access on a port. At most one port per VM may be public at a
    time, and only the primary port is eligible — this is the mechanism a public URL comes from,
    distinct from an invite link (a time-limited, per-request URL any port can mint, not gated on this
    flag). Setting `public: false` always succeeds, on any port.

    Port 80 is where a desktop's viewer listens, with no password of its own, so making it public on a
    VM whose guest has the desktop (cove asks the guest for its desktop marker, whatever the image is
    called) is refused with **422** `port_not_allowed` unless the body carries `allow_desktop: true` and
    the caller also holds the shell right (a desktop is a shell as the desktop user), and an API key
    also holds `vms:exec`; without them the flag changes nothing. The override applies only while no
    desktop session is running: while the VM's desktop is starting, on, stopping or failed, making port
    80 public is refused with the same 422 whatever `allow_desktop` says, since publishing it would hand
    the live session to anyone with the link. On a running VM whose desktop's viewer uses port 80 itself
    (an older image) it is refused whether the desktop is on or off; where the viewer has a port of its
    own, port 80 is yours and needs no flag. Cove asks the running VM itself rather than trusting its
    record (an agent inside may have started the desktop), and refuses too when it cannot confirm the
    desktop is off: the guest does not answer, or the VM is paused or hibernated and cannot be asked. A
    used override is audited (`vm.port.desktop_public_allowed`, naming the caller and the VM). A repeat
    of `public: true` on a port that is already public changes nothing. Other ports and other images are
    unaffected. Port 5900 (VNC) is never accepted on any port route, and a create asking for it is
    refused with the same 422 before it is accepted.

    Returns **422** `port_not_primary` when setting `public: true` on a non-primary port — the body is
    an `ApiError` envelope with two extra fields not modeled in the schema: `port` (the port attempted)
    and `primary_port` (the VM's actual primary). A VM that does not exist, or is not visible to the
    caller, returns 404 (existence non-leak).

    Args:
        name (str):
        port (int):
        body (SetPublicRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | PortNotPrimaryBody | ScopeDeniedBody | SetPortPublicResponse]
    """

    kwargs = _get_kwargs(
        name=name,
        port=port,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    name: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: SetPublicRequest,
) -> (
    ApiError
    | CliTooOldBody
    | PortNotPrimaryBody
    | ScopeDeniedBody
    | SetPortPublicResponse
    | None
):
    """Toggle public (unauthenticated) access on the primary port

     Sets or clears unauthenticated public access on a port. At most one port per VM may be public at a
    time, and only the primary port is eligible — this is the mechanism a public URL comes from,
    distinct from an invite link (a time-limited, per-request URL any port can mint, not gated on this
    flag). Setting `public: false` always succeeds, on any port.

    Port 80 is where a desktop's viewer listens, with no password of its own, so making it public on a
    VM whose guest has the desktop (cove asks the guest for its desktop marker, whatever the image is
    called) is refused with **422** `port_not_allowed` unless the body carries `allow_desktop: true` and
    the caller also holds the shell right (a desktop is a shell as the desktop user), and an API key
    also holds `vms:exec`; without them the flag changes nothing. The override applies only while no
    desktop session is running: while the VM's desktop is starting, on, stopping or failed, making port
    80 public is refused with the same 422 whatever `allow_desktop` says, since publishing it would hand
    the live session to anyone with the link. On a running VM whose desktop's viewer uses port 80 itself
    (an older image) it is refused whether the desktop is on or off; where the viewer has a port of its
    own, port 80 is yours and needs no flag. Cove asks the running VM itself rather than trusting its
    record (an agent inside may have started the desktop), and refuses too when it cannot confirm the
    desktop is off: the guest does not answer, or the VM is paused or hibernated and cannot be asked. A
    used override is audited (`vm.port.desktop_public_allowed`, naming the caller and the VM). A repeat
    of `public: true` on a port that is already public changes nothing. Other ports and other images are
    unaffected. Port 5900 (VNC) is never accepted on any port route, and a create asking for it is
    refused with the same 422 before it is accepted.

    Returns **422** `port_not_primary` when setting `public: true` on a non-primary port — the body is
    an `ApiError` envelope with two extra fields not modeled in the schema: `port` (the port attempted)
    and `primary_port` (the VM's actual primary). A VM that does not exist, or is not visible to the
    caller, returns 404 (existence non-leak).

    Args:
        name (str):
        port (int):
        body (SetPublicRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | PortNotPrimaryBody | ScopeDeniedBody | SetPortPublicResponse
    """

    return (
        await asyncio_detailed(
            name=name,
            port=port,
            client=client,
            body=body,
        )
    ).parsed
