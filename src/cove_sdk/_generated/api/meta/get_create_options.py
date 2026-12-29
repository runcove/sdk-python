from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.create_options import CreateOptions
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    image: str | Unset = UNSET,
    cpus: int | Unset = UNSET,
    memory_mb: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["image"] = image

    params["cpus"] = cpus

    params["memory_mb"] = memory_mb

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/me/create-options",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | CreateOptions | None:
    if response.status_code == 200:
        response_200 = CreateOptions.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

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
) -> Response[ApiError | CliTooOldBody | CreateOptions]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    image: str | Unset = UNSET,
    cpus: int | Unset = UNSET,
    memory_mb: int | Unset = UNSET,
) -> Response[ApiError | CliTooOldBody | CreateOptions]:
    """What the caller may choose for a new VM

     The quotas the caller can charge a new VM to, their own first, each with what is left of it and
    whether a VM of the size asked about would be let through, its disk included; and the choices for
    expiry and auto-pause. It only reads: nothing is reserved, and `POST /api/vms` decides again. What
    is left out counts as it does there: no `image` is the default one, no size the image's own.

    It is about the quotas alone. A size outside the server's limits, or a cluster without room, is
    refused by the create.

    For a person. A team key and a service key are charged where they are bound and have nothing to
    choose: they get `validation_failed`. An agent's sign-in and a CI sign-in get `resource_not_found`,
    as for everything under `/api/me/`.

    Carries **no** `x-required-scope`, like `GET /api/me`, which shows the caller the same quotas. Only
    the names of a team's admins, in `advice`, need `teams:read`: a key without it reads "a team admin".
    Served from API version 18.

    Args:
        image (str | Unset):
        cpus (int | Unset):
        memory_mb (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | CreateOptions]
    """

    kwargs = _get_kwargs(
        image=image,
        cpus=cpus,
        memory_mb=memory_mb,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    image: str | Unset = UNSET,
    cpus: int | Unset = UNSET,
    memory_mb: int | Unset = UNSET,
) -> ApiError | CliTooOldBody | CreateOptions | None:
    """What the caller may choose for a new VM

     The quotas the caller can charge a new VM to, their own first, each with what is left of it and
    whether a VM of the size asked about would be let through, its disk included; and the choices for
    expiry and auto-pause. It only reads: nothing is reserved, and `POST /api/vms` decides again. What
    is left out counts as it does there: no `image` is the default one, no size the image's own.

    It is about the quotas alone. A size outside the server's limits, or a cluster without room, is
    refused by the create.

    For a person. A team key and a service key are charged where they are bound and have nothing to
    choose: they get `validation_failed`. An agent's sign-in and a CI sign-in get `resource_not_found`,
    as for everything under `/api/me/`.

    Carries **no** `x-required-scope`, like `GET /api/me`, which shows the caller the same quotas. Only
    the names of a team's admins, in `advice`, need `teams:read`: a key without it reads "a team admin".
    Served from API version 18.

    Args:
        image (str | Unset):
        cpus (int | Unset):
        memory_mb (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | CreateOptions
    """

    return sync_detailed(
        client=client,
        image=image,
        cpus=cpus,
        memory_mb=memory_mb,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    image: str | Unset = UNSET,
    cpus: int | Unset = UNSET,
    memory_mb: int | Unset = UNSET,
) -> Response[ApiError | CliTooOldBody | CreateOptions]:
    """What the caller may choose for a new VM

     The quotas the caller can charge a new VM to, their own first, each with what is left of it and
    whether a VM of the size asked about would be let through, its disk included; and the choices for
    expiry and auto-pause. It only reads: nothing is reserved, and `POST /api/vms` decides again. What
    is left out counts as it does there: no `image` is the default one, no size the image's own.

    It is about the quotas alone. A size outside the server's limits, or a cluster without room, is
    refused by the create.

    For a person. A team key and a service key are charged where they are bound and have nothing to
    choose: they get `validation_failed`. An agent's sign-in and a CI sign-in get `resource_not_found`,
    as for everything under `/api/me/`.

    Carries **no** `x-required-scope`, like `GET /api/me`, which shows the caller the same quotas. Only
    the names of a team's admins, in `advice`, need `teams:read`: a key without it reads "a team admin".
    Served from API version 18.

    Args:
        image (str | Unset):
        cpus (int | Unset):
        memory_mb (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | CreateOptions]
    """

    kwargs = _get_kwargs(
        image=image,
        cpus=cpus,
        memory_mb=memory_mb,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    image: str | Unset = UNSET,
    cpus: int | Unset = UNSET,
    memory_mb: int | Unset = UNSET,
) -> ApiError | CliTooOldBody | CreateOptions | None:
    """What the caller may choose for a new VM

     The quotas the caller can charge a new VM to, their own first, each with what is left of it and
    whether a VM of the size asked about would be let through, its disk included; and the choices for
    expiry and auto-pause. It only reads: nothing is reserved, and `POST /api/vms` decides again. What
    is left out counts as it does there: no `image` is the default one, no size the image's own.

    It is about the quotas alone. A size outside the server's limits, or a cluster without room, is
    refused by the create.

    For a person. A team key and a service key are charged where they are bound and have nothing to
    choose: they get `validation_failed`. An agent's sign-in and a CI sign-in get `resource_not_found`,
    as for everything under `/api/me/`.

    Carries **no** `x-required-scope`, like `GET /api/me`, which shows the caller the same quotas. Only
    the names of a team's admins, in `advice`, need `teams:read`: a key without it reads "a team admin".
    Served from API version 18.

    Args:
        image (str | Unset):
        cpus (int | Unset):
        memory_mb (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | CreateOptions
    """

    return (
        await asyncio_detailed(
            client=client,
            image=image,
            cpus=cpus,
            memory_mb=memory_mb,
        )
    ).parsed
