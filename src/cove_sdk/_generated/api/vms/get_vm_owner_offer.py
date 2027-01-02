from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.owner_offer_detail_dto import OwnerOfferDetailDto
from ...models.scope_denied_body import ScopeDeniedBody
from ...types import Response


def _get_kwargs(
    name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/vms/{name}/owner-offer".format(
            name=quote(str(name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | OwnerOfferDetailDto | ScopeDeniedBody | None:
    if response.status_code == 200:
        response_200 = OwnerOfferDetailDto.from_dict(response.json())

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
) -> Response[ApiError | CliTooOldBody | OwnerOfferDetailDto | ScopeDeniedBody]:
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
) -> Response[ApiError | CliTooOldBody | OwnerOfferDetailDto | ScopeDeniedBody]:
    """Read a VM's pending owner offer

     The pending offer of the VM, and everyone who can still SSH into it or run commands in it once the
    recipient owns it: the previous owner and the team's other members, the team's admins, fleet
    administrators and whoever it is shared with. The recipient reads it before accepting: all of them
    will be able to read the recipient's own secrets and those of all their teams. `leaves_project` says
    whether the VM would leave a project: a VM that is in one does, unless its owner and the recipient
    are both in that project. For a VM in no project it is `false`. The offerer side and the recipient
    may read it; anyone else gets 404, as does a VM with no pending offer.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | OwnerOfferDetailDto | ScopeDeniedBody]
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
) -> ApiError | CliTooOldBody | OwnerOfferDetailDto | ScopeDeniedBody | None:
    """Read a VM's pending owner offer

     The pending offer of the VM, and everyone who can still SSH into it or run commands in it once the
    recipient owns it: the previous owner and the team's other members, the team's admins, fleet
    administrators and whoever it is shared with. The recipient reads it before accepting: all of them
    will be able to read the recipient's own secrets and those of all their teams. `leaves_project` says
    whether the VM would leave a project: a VM that is in one does, unless its owner and the recipient
    are both in that project. For a VM in no project it is `false`. The offerer side and the recipient
    may read it; anyone else gets 404, as does a VM with no pending offer.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | OwnerOfferDetailDto | ScopeDeniedBody
    """

    return sync_detailed(
        name=name,
        client=client,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | CliTooOldBody | OwnerOfferDetailDto | ScopeDeniedBody]:
    """Read a VM's pending owner offer

     The pending offer of the VM, and everyone who can still SSH into it or run commands in it once the
    recipient owns it: the previous owner and the team's other members, the team's admins, fleet
    administrators and whoever it is shared with. The recipient reads it before accepting: all of them
    will be able to read the recipient's own secrets and those of all their teams. `leaves_project` says
    whether the VM would leave a project: a VM that is in one does, unless its owner and the recipient
    are both in that project. For a VM in no project it is `false`. The offerer side and the recipient
    may read it; anyone else gets 404, as does a VM with no pending offer.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | OwnerOfferDetailDto | ScopeDeniedBody]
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
) -> ApiError | CliTooOldBody | OwnerOfferDetailDto | ScopeDeniedBody | None:
    """Read a VM's pending owner offer

     The pending offer of the VM, and everyone who can still SSH into it or run commands in it once the
    recipient owns it: the previous owner and the team's other members, the team's admins, fleet
    administrators and whoever it is shared with. The recipient reads it before accepting: all of them
    will be able to read the recipient's own secrets and those of all their teams. `leaves_project` says
    whether the VM would leave a project: a VM that is in one does, unless its owner and the recipient
    are both in that project. For a VM in no project it is `false`. The offerer side and the recipient
    may read it; anyone else gets 404, as does a VM with no pending offer.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | OwnerOfferDetailDto | ScopeDeniedBody
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
        )
    ).parsed
