from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.set_vm_team_request import SetVmTeamRequest
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: SetVmTeamRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/vms/{name}/team".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ApiError | CliTooOldBody | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ApiError | CliTooOldBody]:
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
    body: SetVmTeamRequest,
) -> Response[Any | ApiError | CliTooOldBody]:
    """Attribute a VM to a team

     Charges the VM's resources to the team's quota envelope instead of the owner's personal one. The
    VM's owner must already be a member of the target team.

    Attribution gives every member of the team access to the VM, as a user of it with the team's shell,
    console and power rights, and the team's admins hold the owner's right to share it. It does not hand
    the VM the team's shared secrets: the secrets a VM receives are resolved from its OWNER's scopes.
    Detaching it (`DELETE`) takes that access away again. Both need the `access:write` scope and a
    person (a session, or a personal API key that is not a connected app); a team key, a service key and
    a connected app get the same 404 as for an unknown VM. See the Team/Project distinction in the
    vocabulary guide (Team is people who share access; Project is a scope secrets belong to, with no VM
    access of its own).

    Args:
        name (str):
        body (SetVmTeamRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | CliTooOldBody]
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
    body: SetVmTeamRequest,
) -> Any | ApiError | CliTooOldBody | None:
    """Attribute a VM to a team

     Charges the VM's resources to the team's quota envelope instead of the owner's personal one. The
    VM's owner must already be a member of the target team.

    Attribution gives every member of the team access to the VM, as a user of it with the team's shell,
    console and power rights, and the team's admins hold the owner's right to share it. It does not hand
    the VM the team's shared secrets: the secrets a VM receives are resolved from its OWNER's scopes.
    Detaching it (`DELETE`) takes that access away again. Both need the `access:write` scope and a
    person (a session, or a personal API key that is not a connected app); a team key, a service key and
    a connected app get the same 404 as for an unknown VM. See the Team/Project distinction in the
    vocabulary guide (Team is people who share access; Project is a scope secrets belong to, with no VM
    access of its own).

    Args:
        name (str):
        body (SetVmTeamRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | CliTooOldBody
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
    body: SetVmTeamRequest,
) -> Response[Any | ApiError | CliTooOldBody]:
    """Attribute a VM to a team

     Charges the VM's resources to the team's quota envelope instead of the owner's personal one. The
    VM's owner must already be a member of the target team.

    Attribution gives every member of the team access to the VM, as a user of it with the team's shell,
    console and power rights, and the team's admins hold the owner's right to share it. It does not hand
    the VM the team's shared secrets: the secrets a VM receives are resolved from its OWNER's scopes.
    Detaching it (`DELETE`) takes that access away again. Both need the `access:write` scope and a
    person (a session, or a personal API key that is not a connected app); a team key, a service key and
    a connected app get the same 404 as for an unknown VM. See the Team/Project distinction in the
    vocabulary guide (Team is people who share access; Project is a scope secrets belong to, with no VM
    access of its own).

    Args:
        name (str):
        body (SetVmTeamRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | CliTooOldBody]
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
    body: SetVmTeamRequest,
) -> Any | ApiError | CliTooOldBody | None:
    """Attribute a VM to a team

     Charges the VM's resources to the team's quota envelope instead of the owner's personal one. The
    VM's owner must already be a member of the target team.

    Attribution gives every member of the team access to the VM, as a user of it with the team's shell,
    console and power rights, and the team's admins hold the owner's right to share it. It does not hand
    the VM the team's shared secrets: the secrets a VM receives are resolved from its OWNER's scopes.
    Detaching it (`DELETE`) takes that access away again. Both need the `access:write` scope and a
    person (a session, or a personal API key that is not a connected app); a team key, a service key and
    a connected app get the same 404 as for an unknown VM. See the Team/Project distinction in the
    vocabulary guide (Team is people who share access; Project is a scope secrets belong to, with no VM
    access of its own).

    Args:
        name (str):
        body (SetVmTeamRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | CliTooOldBody
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
        )
    ).parsed
