from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.scope_denied_body import ScopeDeniedBody
from ...models.stop_vm_answer import StopVmAnswer
from ...types import Response


def _get_kwargs(
    name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/vms/{name}/stop".format(
            name=quote(str(name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ScopeDeniedBody | CliTooOldBody | StopVmAnswer | None:
    if response.status_code == 202:
        response_202 = StopVmAnswer.from_dict(response.json())

        return response_202

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:

        def _parse_response_403(data: object) -> ApiError | ScopeDeniedBody:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_vm_stop_forbidden_response_type_0 = (
                    ScopeDeniedBody.from_dict(data)
                )

                return componentsschemas_vm_stop_forbidden_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_vm_stop_forbidden_response_type_1 = ApiError.from_dict(
                data
            )

            return componentsschemas_vm_stop_forbidden_response_type_1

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
) -> Response[ApiError | ScopeDeniedBody | CliTooOldBody | StopVmAnswer]:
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
) -> Response[ApiError | ScopeDeniedBody | CliTooOldBody | StopVmAnswer]:
    """Stop a VM

     Initiates a graceful shutdown and returns **202**. The VM moves through `stopping` to `stopped`;
    watch `GET /api/vms/{name}` or the lifecycle event stream for the transition. A VM already stopped
    is accepted as a no-op. A VM set to be deleted when it stops is stopped only by a caller who may
    delete it (its owner, an admin of its team or a Cove administrator); for them the answer says the
    stop schedules its deletion, and anyone else is refused with 403 and may pause the VM instead.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | ScopeDeniedBody | CliTooOldBody | StopVmAnswer]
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
) -> ApiError | ScopeDeniedBody | CliTooOldBody | StopVmAnswer | None:
    """Stop a VM

     Initiates a graceful shutdown and returns **202**. The VM moves through `stopping` to `stopped`;
    watch `GET /api/vms/{name}` or the lifecycle event stream for the transition. A VM already stopped
    is accepted as a no-op. A VM set to be deleted when it stops is stopped only by a caller who may
    delete it (its owner, an admin of its team or a Cove administrator); for them the answer says the
    stop schedules its deletion, and anyone else is refused with 403 and may pause the VM instead.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | ScopeDeniedBody | CliTooOldBody | StopVmAnswer
    """

    return sync_detailed(
        name=name,
        client=client,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | ScopeDeniedBody | CliTooOldBody | StopVmAnswer]:
    """Stop a VM

     Initiates a graceful shutdown and returns **202**. The VM moves through `stopping` to `stopped`;
    watch `GET /api/vms/{name}` or the lifecycle event stream for the transition. A VM already stopped
    is accepted as a no-op. A VM set to be deleted when it stops is stopped only by a caller who may
    delete it (its owner, an admin of its team or a Cove administrator); for them the answer says the
    stop schedules its deletion, and anyone else is refused with 403 and may pause the VM instead.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | ScopeDeniedBody | CliTooOldBody | StopVmAnswer]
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
) -> ApiError | ScopeDeniedBody | CliTooOldBody | StopVmAnswer | None:
    """Stop a VM

     Initiates a graceful shutdown and returns **202**. The VM moves through `stopping` to `stopped`;
    watch `GET /api/vms/{name}` or the lifecycle event stream for the transition. A VM already stopped
    is accepted as a no-op. A VM set to be deleted when it stops is stopped only by a caller who may
    delete it (its owner, an admin of its team or a Cove administrator); for them the answer says the
    stop schedules its deletion, and anyone else is refused with 403 and may pause the VM instead.

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | ScopeDeniedBody | CliTooOldBody | StopVmAnswer
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
        )
    ).parsed
