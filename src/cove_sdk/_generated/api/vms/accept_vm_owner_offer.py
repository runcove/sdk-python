from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.owner_accept_dto import OwnerAcceptDto
from ...models.scope_denied_body import ScopeDeniedBody
from ...types import Response


def _get_kwargs(
    name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/vms/{name}/owner-offer/accept".format(
            name=quote(str(name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | OwnerAcceptDto | ScopeDeniedBody | None:
    if response.status_code == 200:
        response_200 = OwnerAcceptDto.from_dict(response.json())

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
) -> Response[ApiError | CliTooOldBody | OwnerAcceptDto | ScopeDeniedBody]:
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
) -> Response[ApiError | CliTooOldBody | OwnerAcceptDto | ScopeDeniedBody]:
    """Accept a VM's pending owner offer

     Makes the caller the VM's owner. Only the recipient accepts, as a person: their own session or
    personal API key with the `access:write` scope. A connected app's key, an agent's restricted sign-
    in, a team or service key and an administrator acting for them get the 404 of an unknown VM, and the
    refusal is audited. Every condition is read again: the recipient is still a member of the team, the
    VM is still in it and still its offerer's, the offerer may still offer it and the offer has not run
    out; an offer that fails one lapses (404).

    The VM's secrets are delivered again: the previous owner's own secrets and those of their other
    teams leave the VM, then the new owner's own and those of all their teams arrive. When that fails,
    `secrets_failure` says whether the previous owner's may still be in the VM until its next start, or
    the VM has none or only some of the new owner's yet. A VM that is in a project stays in it only if
    the previous and the new owner are both in it; otherwise its `project` tag is taken off. The
    previous owner reads in their activity that the VM has a new owner, and who had offered it. The
    answer lists everyone who can still SSH or exec into the VM, the outcome of the re-delivery and, as
    `left_project`, whether the VM left a project.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | OwnerAcceptDto | ScopeDeniedBody]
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
) -> ApiError | CliTooOldBody | OwnerAcceptDto | ScopeDeniedBody | None:
    """Accept a VM's pending owner offer

     Makes the caller the VM's owner. Only the recipient accepts, as a person: their own session or
    personal API key with the `access:write` scope. A connected app's key, an agent's restricted sign-
    in, a team or service key and an administrator acting for them get the 404 of an unknown VM, and the
    refusal is audited. Every condition is read again: the recipient is still a member of the team, the
    VM is still in it and still its offerer's, the offerer may still offer it and the offer has not run
    out; an offer that fails one lapses (404).

    The VM's secrets are delivered again: the previous owner's own secrets and those of their other
    teams leave the VM, then the new owner's own and those of all their teams arrive. When that fails,
    `secrets_failure` says whether the previous owner's may still be in the VM until its next start, or
    the VM has none or only some of the new owner's yet. A VM that is in a project stays in it only if
    the previous and the new owner are both in it; otherwise its `project` tag is taken off. The
    previous owner reads in their activity that the VM has a new owner, and who had offered it. The
    answer lists everyone who can still SSH or exec into the VM, the outcome of the re-delivery and, as
    `left_project`, whether the VM left a project.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | OwnerAcceptDto | ScopeDeniedBody
    """

    return sync_detailed(
        name=name,
        client=client,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | CliTooOldBody | OwnerAcceptDto | ScopeDeniedBody]:
    """Accept a VM's pending owner offer

     Makes the caller the VM's owner. Only the recipient accepts, as a person: their own session or
    personal API key with the `access:write` scope. A connected app's key, an agent's restricted sign-
    in, a team or service key and an administrator acting for them get the 404 of an unknown VM, and the
    refusal is audited. Every condition is read again: the recipient is still a member of the team, the
    VM is still in it and still its offerer's, the offerer may still offer it and the offer has not run
    out; an offer that fails one lapses (404).

    The VM's secrets are delivered again: the previous owner's own secrets and those of their other
    teams leave the VM, then the new owner's own and those of all their teams arrive. When that fails,
    `secrets_failure` says whether the previous owner's may still be in the VM until its next start, or
    the VM has none or only some of the new owner's yet. A VM that is in a project stays in it only if
    the previous and the new owner are both in it; otherwise its `project` tag is taken off. The
    previous owner reads in their activity that the VM has a new owner, and who had offered it. The
    answer lists everyone who can still SSH or exec into the VM, the outcome of the re-delivery and, as
    `left_project`, whether the VM left a project.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | OwnerAcceptDto | ScopeDeniedBody]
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
) -> ApiError | CliTooOldBody | OwnerAcceptDto | ScopeDeniedBody | None:
    """Accept a VM's pending owner offer

     Makes the caller the VM's owner. Only the recipient accepts, as a person: their own session or
    personal API key with the `access:write` scope. A connected app's key, an agent's restricted sign-
    in, a team or service key and an administrator acting for them get the 404 of an unknown VM, and the
    refusal is audited. Every condition is read again: the recipient is still a member of the team, the
    VM is still in it and still its offerer's, the offerer may still offer it and the offer has not run
    out; an offer that fails one lapses (404).

    The VM's secrets are delivered again: the previous owner's own secrets and those of their other
    teams leave the VM, then the new owner's own and those of all their teams arrive. When that fails,
    `secrets_failure` says whether the previous owner's may still be in the VM until its next start, or
    the VM has none or only some of the new owner's yet. A VM that is in a project stays in it only if
    the previous and the new owner are both in it; otherwise its `project` tag is taken off. The
    previous owner reads in their activity that the VM has a new owner, and who had offered it. The
    answer lists everyone who can still SSH or exec into the VM, the outcome of the re-delivery and, as
    `left_project`, whether the VM left a project.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | OwnerAcceptDto | ScopeDeniedBody
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
        )
    ).parsed
