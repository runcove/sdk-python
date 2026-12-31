from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.sudo_required_body import SudoRequiredBody
from ...types import Response


def _get_kwargs(
    name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/admin/vms/{name}/move".format(
            name=quote(str(name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ApiError | SudoRequiredBody | CliTooOldBody | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ApiError | SudoRequiredBody | CliTooOldBody]:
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
) -> Response[Any | ApiError | SudoRequiredBody | CliTooOldBody]:
    """Cancel a move of a VM to another host

     Ends an open move as long as the new host has not taken the VM's disk, so the VM can be started
    where it is. After the release the old host has to take the VM back first; until it says that it
    has, the move stays open. A move past that point can only be finished, by sending it again.

    A person needs a recent sign-in. Of all API credentials only an administrator's admin key (`cove key
    create --admin`) that holds `admin:fleet:write` runs this, and it needs no sign-in; every other one
    is refused 401 `sudo_required`.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | ApiError | SudoRequiredBody | CliTooOldBody]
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
) -> Any | ApiError | SudoRequiredBody | CliTooOldBody | None:
    """Cancel a move of a VM to another host

     Ends an open move as long as the new host has not taken the VM's disk, so the VM can be started
    where it is. After the release the old host has to take the VM back first; until it says that it
    has, the move stays open. A move past that point can only be finished, by sending it again.

    A person needs a recent sign-in. Of all API credentials only an administrator's admin key (`cove key
    create --admin`) that holds `admin:fleet:write` runs this, and it needs no sign-in; every other one
    is refused 401 `sudo_required`.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | ApiError | SudoRequiredBody | CliTooOldBody
    """

    return sync_detailed(
        name=name,
        client=client,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | ApiError | SudoRequiredBody | CliTooOldBody]:
    """Cancel a move of a VM to another host

     Ends an open move as long as the new host has not taken the VM's disk, so the VM can be started
    where it is. After the release the old host has to take the VM back first; until it says that it
    has, the move stays open. A move past that point can only be finished, by sending it again.

    A person needs a recent sign-in. Of all API credentials only an administrator's admin key (`cove key
    create --admin`) that holds `admin:fleet:write` runs this, and it needs no sign-in; every other one
    is refused 401 `sudo_required`.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | ApiError | SudoRequiredBody | CliTooOldBody]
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
) -> Any | ApiError | SudoRequiredBody | CliTooOldBody | None:
    """Cancel a move of a VM to another host

     Ends an open move as long as the new host has not taken the VM's disk, so the VM can be started
    where it is. After the release the old host has to take the VM back first; until it says that it
    has, the move stays open. A move past that point can only be finished, by sending it again.

    A person needs a recent sign-in. Of all API credentials only an administrator's admin key (`cove key
    create --admin`) that holds `admin:fleet:write` runs this, and it needs no sign-in; every other one
    is refused 401 `sudo_required`.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | ApiError | SudoRequiredBody | CliTooOldBody
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
        )
    ).parsed
