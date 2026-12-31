from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.move_vm_request import MoveVmRequest
from ...models.move_vm_response import MoveVmResponse
from ...models.sudo_required_body import SudoRequiredBody
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: MoveVmRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/admin/vms/{name}/move".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SudoRequiredBody | CliTooOldBody | MoveVmResponse | None:
    if response.status_code == 200:
        response_200 = MoveVmResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:

        def _parse_response_401(data: object) -> ApiError | SudoRequiredBody:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_sensitive_op_unauthorized_response_type_0 = (
                    ApiError.from_dict(data)
                )

                return componentsschemas_sensitive_op_unauthorized_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_sensitive_op_unauthorized_response_type_1 = (
                SudoRequiredBody.from_dict(data)
            )

            return componentsschemas_sensitive_op_unauthorized_response_type_1

        response_401 = _parse_response_401(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ApiError.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ApiError.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = ApiError.from_dict(response.json())

        return response_422

    if response.status_code == 426:
        response_426 = CliTooOldBody.from_dict(response.json())

        return response_426

    if response.status_code == 429:
        response_429 = ApiError.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = ApiError.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | SudoRequiredBody | CliTooOldBody | MoveVmResponse]:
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
    body: MoveVmRequest,
) -> Response[ApiError | SudoRequiredBody | CliTooOldBody | MoveVmResponse]:
    """Move a stopped VM to another host

     Moves a stopped VM whose disk is in the bucket to another host of the fleet, and answers once the VM
    is there. The same request again goes on with a move that stopped; no other operation changes the VM
    until its move is finished or cancelled.

    Send `dry_run: true` first. It reports the open invites on the VM's published ports, which the move
    ends, and how far an earlier run of the move got. It changes nothing and does not ask the new host,
    so the move itself may still be refused.

    `ends` in its answer lists what else the move ends. Show it to the person, and start the move with
    its `seen`. Without `seen`, or when the list has changed since, the start answers `409` with the
    code `ends_not_seen` or `ends_changed`, and nothing changes.

    A move goes on only once everything it ended is confirmed. Until then it answers `409` with the code
    `ends_not_confirmed`, and the message says what it waits for. Repeat the request to go on, or cancel
    the move; what it ended stays ended.

    Right after a stop the VM's last data may still be on its way to the bucket. Both requests then
    answer `409` with the code `disk_upload_pending`; repeat the dry run until it answers, then send the
    move.

    A person needs a recent sign-in, for a dry run too: the new host gets the VM's whole disk. Of all
    API credentials only an administrator's admin key (`cove key create --admin`) that holds
    `admin:fleet:write` runs this, and it needs no sign-in; every other one is refused 401
    `sudo_required`.

    A move can take minutes. A client disconnect does not stop it.

    Args:
        name (str):
        body (MoveVmRequest): `POST /api/admin/vms/{name}/move` request body. An unknown field is
            refused, so a misspelt `dry_run` can never start the real move.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | SudoRequiredBody | CliTooOldBody | MoveVmResponse]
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
    body: MoveVmRequest,
) -> ApiError | SudoRequiredBody | CliTooOldBody | MoveVmResponse | None:
    """Move a stopped VM to another host

     Moves a stopped VM whose disk is in the bucket to another host of the fleet, and answers once the VM
    is there. The same request again goes on with a move that stopped; no other operation changes the VM
    until its move is finished or cancelled.

    Send `dry_run: true` first. It reports the open invites on the VM's published ports, which the move
    ends, and how far an earlier run of the move got. It changes nothing and does not ask the new host,
    so the move itself may still be refused.

    `ends` in its answer lists what else the move ends. Show it to the person, and start the move with
    its `seen`. Without `seen`, or when the list has changed since, the start answers `409` with the
    code `ends_not_seen` or `ends_changed`, and nothing changes.

    A move goes on only once everything it ended is confirmed. Until then it answers `409` with the code
    `ends_not_confirmed`, and the message says what it waits for. Repeat the request to go on, or cancel
    the move; what it ended stays ended.

    Right after a stop the VM's last data may still be on its way to the bucket. Both requests then
    answer `409` with the code `disk_upload_pending`; repeat the dry run until it answers, then send the
    move.

    A person needs a recent sign-in, for a dry run too: the new host gets the VM's whole disk. Of all
    API credentials only an administrator's admin key (`cove key create --admin`) that holds
    `admin:fleet:write` runs this, and it needs no sign-in; every other one is refused 401
    `sudo_required`.

    A move can take minutes. A client disconnect does not stop it.

    Args:
        name (str):
        body (MoveVmRequest): `POST /api/admin/vms/{name}/move` request body. An unknown field is
            refused, so a misspelt `dry_run` can never start the real move.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | SudoRequiredBody | CliTooOldBody | MoveVmResponse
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
    body: MoveVmRequest,
) -> Response[ApiError | SudoRequiredBody | CliTooOldBody | MoveVmResponse]:
    """Move a stopped VM to another host

     Moves a stopped VM whose disk is in the bucket to another host of the fleet, and answers once the VM
    is there. The same request again goes on with a move that stopped; no other operation changes the VM
    until its move is finished or cancelled.

    Send `dry_run: true` first. It reports the open invites on the VM's published ports, which the move
    ends, and how far an earlier run of the move got. It changes nothing and does not ask the new host,
    so the move itself may still be refused.

    `ends` in its answer lists what else the move ends. Show it to the person, and start the move with
    its `seen`. Without `seen`, or when the list has changed since, the start answers `409` with the
    code `ends_not_seen` or `ends_changed`, and nothing changes.

    A move goes on only once everything it ended is confirmed. Until then it answers `409` with the code
    `ends_not_confirmed`, and the message says what it waits for. Repeat the request to go on, or cancel
    the move; what it ended stays ended.

    Right after a stop the VM's last data may still be on its way to the bucket. Both requests then
    answer `409` with the code `disk_upload_pending`; repeat the dry run until it answers, then send the
    move.

    A person needs a recent sign-in, for a dry run too: the new host gets the VM's whole disk. Of all
    API credentials only an administrator's admin key (`cove key create --admin`) that holds
    `admin:fleet:write` runs this, and it needs no sign-in; every other one is refused 401
    `sudo_required`.

    A move can take minutes. A client disconnect does not stop it.

    Args:
        name (str):
        body (MoveVmRequest): `POST /api/admin/vms/{name}/move` request body. An unknown field is
            refused, so a misspelt `dry_run` can never start the real move.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | SudoRequiredBody | CliTooOldBody | MoveVmResponse]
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
    body: MoveVmRequest,
) -> ApiError | SudoRequiredBody | CliTooOldBody | MoveVmResponse | None:
    """Move a stopped VM to another host

     Moves a stopped VM whose disk is in the bucket to another host of the fleet, and answers once the VM
    is there. The same request again goes on with a move that stopped; no other operation changes the VM
    until its move is finished or cancelled.

    Send `dry_run: true` first. It reports the open invites on the VM's published ports, which the move
    ends, and how far an earlier run of the move got. It changes nothing and does not ask the new host,
    so the move itself may still be refused.

    `ends` in its answer lists what else the move ends. Show it to the person, and start the move with
    its `seen`. Without `seen`, or when the list has changed since, the start answers `409` with the
    code `ends_not_seen` or `ends_changed`, and nothing changes.

    A move goes on only once everything it ended is confirmed. Until then it answers `409` with the code
    `ends_not_confirmed`, and the message says what it waits for. Repeat the request to go on, or cancel
    the move; what it ended stays ended.

    Right after a stop the VM's last data may still be on its way to the bucket. Both requests then
    answer `409` with the code `disk_upload_pending`; repeat the dry run until it answers, then send the
    move.

    A person needs a recent sign-in, for a dry run too: the new host gets the VM's whole disk. Of all
    API credentials only an administrator's admin key (`cove key create --admin`) that holds
    `admin:fleet:write` runs this, and it needs no sign-in; every other one is refused 401
    `sudo_required`.

    A move can take minutes. A client disconnect does not stop it.

    Args:
        name (str):
        body (MoveVmRequest): `POST /api/admin/vms/{name}/move` request body. An unknown field is
            refused, so a misspelt `dry_run` can never start the real move.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | SudoRequiredBody | CliTooOldBody | MoveVmResponse
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
        )
    ).parsed
