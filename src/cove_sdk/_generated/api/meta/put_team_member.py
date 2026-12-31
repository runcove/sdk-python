from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.put_team_member_request import PutTeamMemberRequest
from ...models.team_member_role_response import TeamMemberRoleResponse
from ...types import Response


def _get_kwargs(
    name: str,
    username: str,
    *,
    body: PutTeamMemberRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/teams/{name}/members/{username}".format(
            name=quote(str(name), safe=""),
            username=quote(str(username), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | TeamMemberRoleResponse | None:
    if response.status_code == 200:
        response_200 = TeamMemberRoleResponse.from_dict(response.json())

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
) -> Response[ApiError | CliTooOldBody | TeamMemberRoleResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    name: str,
    username: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutTeamMemberRequest,
) -> Response[ApiError | CliTooOldBody | TeamMemberRoleResponse]:
    """Set a team member's role

     Admin only (an admin key with `teams:write`, or an administrator's session). The person must already
    be a member, and must not be disabled. With `[teams] member_rights` on, the team's own admin may
    also set `admin` or `member` for a member of their own team (never `viewer`); every other caller
    gets 403 whatever the server's settings. The body `{"role": "admin" | "member" | "viewer"}` sets the
    role. A viewer sees the team's VMs and its quota, and nothing more. A member who becomes a viewer
    has the team's SSH role withdrawn and every VM counted to the team returned to personal; the answer
    names each VM returned, and in `vms_left` each that still counts to the team because it could not go
    back yet: Cove goes on trying. Becoming a member or admin again does not count them to the team
    again. The same role again changes nothing and writes no audit row.

    Served on every listener, including the external API listener.

    Args:
        name (str):
        username (str):
        body (PutTeamMemberRequest): The body of `PUT /teams/{name}/members/{username}`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | TeamMemberRoleResponse]
    """

    kwargs = _get_kwargs(
        name=name,
        username=username,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    name: str,
    username: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutTeamMemberRequest,
) -> ApiError | CliTooOldBody | TeamMemberRoleResponse | None:
    """Set a team member's role

     Admin only (an admin key with `teams:write`, or an administrator's session). The person must already
    be a member, and must not be disabled. With `[teams] member_rights` on, the team's own admin may
    also set `admin` or `member` for a member of their own team (never `viewer`); every other caller
    gets 403 whatever the server's settings. The body `{"role": "admin" | "member" | "viewer"}` sets the
    role. A viewer sees the team's VMs and its quota, and nothing more. A member who becomes a viewer
    has the team's SSH role withdrawn and every VM counted to the team returned to personal; the answer
    names each VM returned, and in `vms_left` each that still counts to the team because it could not go
    back yet: Cove goes on trying. Becoming a member or admin again does not count them to the team
    again. The same role again changes nothing and writes no audit row.

    Served on every listener, including the external API listener.

    Args:
        name (str):
        username (str):
        body (PutTeamMemberRequest): The body of `PUT /teams/{name}/members/{username}`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | TeamMemberRoleResponse
    """

    return sync_detailed(
        name=name,
        username=username,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    name: str,
    username: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutTeamMemberRequest,
) -> Response[ApiError | CliTooOldBody | TeamMemberRoleResponse]:
    """Set a team member's role

     Admin only (an admin key with `teams:write`, or an administrator's session). The person must already
    be a member, and must not be disabled. With `[teams] member_rights` on, the team's own admin may
    also set `admin` or `member` for a member of their own team (never `viewer`); every other caller
    gets 403 whatever the server's settings. The body `{"role": "admin" | "member" | "viewer"}` sets the
    role. A viewer sees the team's VMs and its quota, and nothing more. A member who becomes a viewer
    has the team's SSH role withdrawn and every VM counted to the team returned to personal; the answer
    names each VM returned, and in `vms_left` each that still counts to the team because it could not go
    back yet: Cove goes on trying. Becoming a member or admin again does not count them to the team
    again. The same role again changes nothing and writes no audit row.

    Served on every listener, including the external API listener.

    Args:
        name (str):
        username (str):
        body (PutTeamMemberRequest): The body of `PUT /teams/{name}/members/{username}`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | TeamMemberRoleResponse]
    """

    kwargs = _get_kwargs(
        name=name,
        username=username,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    name: str,
    username: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutTeamMemberRequest,
) -> ApiError | CliTooOldBody | TeamMemberRoleResponse | None:
    """Set a team member's role

     Admin only (an admin key with `teams:write`, or an administrator's session). The person must already
    be a member, and must not be disabled. With `[teams] member_rights` on, the team's own admin may
    also set `admin` or `member` for a member of their own team (never `viewer`); every other caller
    gets 403 whatever the server's settings. The body `{"role": "admin" | "member" | "viewer"}` sets the
    role. A viewer sees the team's VMs and its quota, and nothing more. A member who becomes a viewer
    has the team's SSH role withdrawn and every VM counted to the team returned to personal; the answer
    names each VM returned, and in `vms_left` each that still counts to the team because it could not go
    back yet: Cove goes on trying. Becoming a member or admin again does not count them to the team
    again. The same role again changes nothing and writes no audit row.

    Served on every listener, including the external API listener.

    Args:
        name (str):
        username (str):
        body (PutTeamMemberRequest): The body of `PUT /teams/{name}/members/{username}`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | TeamMemberRoleResponse
    """

    return (
        await asyncio_detailed(
            name=name,
            username=username,
            client=client,
            body=body,
        )
    ).parsed
