from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.offer_vm_owner_request import OfferVmOwnerRequest
from ...models.owner_offer_dto import OwnerOfferDto
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: OfferVmOwnerRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/vms/{name}/owner-offer".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | OwnerOfferDto | None:
    if response.status_code == 200:
        response_200 = OwnerOfferDto.from_dict(response.json())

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
) -> Response[ApiError | CliTooOldBody | OwnerOfferDto]:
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
    body: OfferVmOwnerRequest,
) -> Response[ApiError | CliTooOldBody | OwnerOfferDto]:
    """Offer a team VM to another member of its team

     Offers a VM that a person owns and that is attributed to a team to another current member of that
    team. Nothing changes hands until the recipient accepts (`POST /api/vms/{name}/owner-offer/accept`):
    the new owner's own secrets and those of all their teams are delivered to the VM, readable by
    everyone who can get into it, so they must agree. What is on the VM's disk stays there (files, sign-
    ins of programs, keys, shell history): Cove removes only the secrets it put there.

    The VM's owner, a fleet administrator or an admin of the VM's team may offer it, as a person (a
    session, or a personal API key that is not a connected app) with the `access:write` scope; a team
    key, a service key, a connected app and an agent's restricted sign-in get the same 404 as for an
    unknown VM. A VM owned by a team (`team:<slug>`) or a service key, and a VM with no team, are
    refused (422). A VM has one pending offer at a time (409). The offer lapses after seven days, when
    the recipient leaves the team, the VM leaves the team, its owner changes, or the offerer may no
    longer offer it.

    Anything already copied out of the VM cannot be recalled by a transfer: the answer's `notice` says
    so, and the previous owner keeps the access every member of the team has.

    Args:
        name (str):
        body (OfferVmOwnerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | OwnerOfferDto]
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
    body: OfferVmOwnerRequest,
) -> ApiError | CliTooOldBody | OwnerOfferDto | None:
    """Offer a team VM to another member of its team

     Offers a VM that a person owns and that is attributed to a team to another current member of that
    team. Nothing changes hands until the recipient accepts (`POST /api/vms/{name}/owner-offer/accept`):
    the new owner's own secrets and those of all their teams are delivered to the VM, readable by
    everyone who can get into it, so they must agree. What is on the VM's disk stays there (files, sign-
    ins of programs, keys, shell history): Cove removes only the secrets it put there.

    The VM's owner, a fleet administrator or an admin of the VM's team may offer it, as a person (a
    session, or a personal API key that is not a connected app) with the `access:write` scope; a team
    key, a service key, a connected app and an agent's restricted sign-in get the same 404 as for an
    unknown VM. A VM owned by a team (`team:<slug>`) or a service key, and a VM with no team, are
    refused (422). A VM has one pending offer at a time (409). The offer lapses after seven days, when
    the recipient leaves the team, the VM leaves the team, its owner changes, or the offerer may no
    longer offer it.

    Anything already copied out of the VM cannot be recalled by a transfer: the answer's `notice` says
    so, and the previous owner keeps the access every member of the team has.

    Args:
        name (str):
        body (OfferVmOwnerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | OwnerOfferDto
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
    body: OfferVmOwnerRequest,
) -> Response[ApiError | CliTooOldBody | OwnerOfferDto]:
    """Offer a team VM to another member of its team

     Offers a VM that a person owns and that is attributed to a team to another current member of that
    team. Nothing changes hands until the recipient accepts (`POST /api/vms/{name}/owner-offer/accept`):
    the new owner's own secrets and those of all their teams are delivered to the VM, readable by
    everyone who can get into it, so they must agree. What is on the VM's disk stays there (files, sign-
    ins of programs, keys, shell history): Cove removes only the secrets it put there.

    The VM's owner, a fleet administrator or an admin of the VM's team may offer it, as a person (a
    session, or a personal API key that is not a connected app) with the `access:write` scope; a team
    key, a service key, a connected app and an agent's restricted sign-in get the same 404 as for an
    unknown VM. A VM owned by a team (`team:<slug>`) or a service key, and a VM with no team, are
    refused (422). A VM has one pending offer at a time (409). The offer lapses after seven days, when
    the recipient leaves the team, the VM leaves the team, its owner changes, or the offerer may no
    longer offer it.

    Anything already copied out of the VM cannot be recalled by a transfer: the answer's `notice` says
    so, and the previous owner keeps the access every member of the team has.

    Args:
        name (str):
        body (OfferVmOwnerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | OwnerOfferDto]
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
    body: OfferVmOwnerRequest,
) -> ApiError | CliTooOldBody | OwnerOfferDto | None:
    """Offer a team VM to another member of its team

     Offers a VM that a person owns and that is attributed to a team to another current member of that
    team. Nothing changes hands until the recipient accepts (`POST /api/vms/{name}/owner-offer/accept`):
    the new owner's own secrets and those of all their teams are delivered to the VM, readable by
    everyone who can get into it, so they must agree. What is on the VM's disk stays there (files, sign-
    ins of programs, keys, shell history): Cove removes only the secrets it put there.

    The VM's owner, a fleet administrator or an admin of the VM's team may offer it, as a person (a
    session, or a personal API key that is not a connected app) with the `access:write` scope; a team
    key, a service key, a connected app and an agent's restricted sign-in get the same 404 as for an
    unknown VM. A VM owned by a team (`team:<slug>`) or a service key, and a VM with no team, are
    refused (422). A VM has one pending offer at a time (409). The offer lapses after seven days, when
    the recipient leaves the team, the VM leaves the team, its owner changes, or the offerer may no
    longer offer it.

    Anything already copied out of the VM cannot be recalled by a transfer: the answer's `notice` says
    so, and the previous owner keeps the access every member of the team has.

    Args:
        name (str):
        body (OfferVmOwnerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | OwnerOfferDto
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
        )
    ).parsed
