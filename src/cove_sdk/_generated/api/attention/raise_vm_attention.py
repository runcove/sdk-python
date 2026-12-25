from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.raise_attention_request import RaiseAttentionRequest
from ...models.raise_outcome import RaiseOutcome
from ...models.scope_denied_body import ScopeDeniedBody
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: RaiseAttentionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/vms/{name}/attention".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | RaiseOutcome | ScopeDeniedBody | None:
    if response.status_code == 200:
        response_200 = RaiseOutcome.from_dict(response.json())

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
) -> Response[ApiError | CliTooOldBody | RaiseOutcome | ScopeDeniedBody]:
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
    body: RaiseAttentionRequest,
) -> Response[ApiError | CliTooOldBody | RaiseOutcome | ScopeDeniedBody]:
    """Say a VM needs a person

     Raises the VM's "needs a person" signal with a one-line `reason`, for an agent that is stuck and
    wants a person to look. People who can see the VM see a "Needs you" badge on it in the web app, and
    the reason on the VM's page as a plain-text message from an agent, labelled with this key's label
    and id. Cove sends no notification.

    The caller needs the `attention:write` scope and the VM's SSH right. A caller without the right gets
    the same **404** an unknown VM gets.

    One signal per VM: a raise with a different reason replaces it, and a raise of the reason already
    shown moves its expiry and passes the signal to this key. It lasts 12 hours from the last raise
    (`[service.attention] expiry_secs`) and ends sooner when it is cleared, the VM stops, hibernates or
    is deleted, or this key is revoked. A raise on the same VM within 10 seconds of the last one, or the
    61st by one key within an hour, is **429**.

    The reason is refused with **422**, and nothing is stored, when it is empty after trimming, longer
    than 200 characters or 800 bytes, or holds a control character (a newline, tab or ESC included) or a
    Unicode format character (a bidi override or isolate, a zero-width character, the byte-order mark).
    The audit row names the key and the caller's address and holds the reason's length and a short hash,
    never the reason.

    Args:
        name (str):
        body (RaiseAttentionRequest): Request body for `PUT /api/vms/{name}/attention`.

            Deliberately not `Debug`: a derived `Debug` would print the text into any
            log line that formats the request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | RaiseOutcome | ScopeDeniedBody]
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
    body: RaiseAttentionRequest,
) -> ApiError | CliTooOldBody | RaiseOutcome | ScopeDeniedBody | None:
    """Say a VM needs a person

     Raises the VM's "needs a person" signal with a one-line `reason`, for an agent that is stuck and
    wants a person to look. People who can see the VM see a "Needs you" badge on it in the web app, and
    the reason on the VM's page as a plain-text message from an agent, labelled with this key's label
    and id. Cove sends no notification.

    The caller needs the `attention:write` scope and the VM's SSH right. A caller without the right gets
    the same **404** an unknown VM gets.

    One signal per VM: a raise with a different reason replaces it, and a raise of the reason already
    shown moves its expiry and passes the signal to this key. It lasts 12 hours from the last raise
    (`[service.attention] expiry_secs`) and ends sooner when it is cleared, the VM stops, hibernates or
    is deleted, or this key is revoked. A raise on the same VM within 10 seconds of the last one, or the
    61st by one key within an hour, is **429**.

    The reason is refused with **422**, and nothing is stored, when it is empty after trimming, longer
    than 200 characters or 800 bytes, or holds a control character (a newline, tab or ESC included) or a
    Unicode format character (a bidi override or isolate, a zero-width character, the byte-order mark).
    The audit row names the key and the caller's address and holds the reason's length and a short hash,
    never the reason.

    Args:
        name (str):
        body (RaiseAttentionRequest): Request body for `PUT /api/vms/{name}/attention`.

            Deliberately not `Debug`: a derived `Debug` would print the text into any
            log line that formats the request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | RaiseOutcome | ScopeDeniedBody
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
    body: RaiseAttentionRequest,
) -> Response[ApiError | CliTooOldBody | RaiseOutcome | ScopeDeniedBody]:
    """Say a VM needs a person

     Raises the VM's "needs a person" signal with a one-line `reason`, for an agent that is stuck and
    wants a person to look. People who can see the VM see a "Needs you" badge on it in the web app, and
    the reason on the VM's page as a plain-text message from an agent, labelled with this key's label
    and id. Cove sends no notification.

    The caller needs the `attention:write` scope and the VM's SSH right. A caller without the right gets
    the same **404** an unknown VM gets.

    One signal per VM: a raise with a different reason replaces it, and a raise of the reason already
    shown moves its expiry and passes the signal to this key. It lasts 12 hours from the last raise
    (`[service.attention] expiry_secs`) and ends sooner when it is cleared, the VM stops, hibernates or
    is deleted, or this key is revoked. A raise on the same VM within 10 seconds of the last one, or the
    61st by one key within an hour, is **429**.

    The reason is refused with **422**, and nothing is stored, when it is empty after trimming, longer
    than 200 characters or 800 bytes, or holds a control character (a newline, tab or ESC included) or a
    Unicode format character (a bidi override or isolate, a zero-width character, the byte-order mark).
    The audit row names the key and the caller's address and holds the reason's length and a short hash,
    never the reason.

    Args:
        name (str):
        body (RaiseAttentionRequest): Request body for `PUT /api/vms/{name}/attention`.

            Deliberately not `Debug`: a derived `Debug` would print the text into any
            log line that formats the request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | RaiseOutcome | ScopeDeniedBody]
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
    body: RaiseAttentionRequest,
) -> ApiError | CliTooOldBody | RaiseOutcome | ScopeDeniedBody | None:
    """Say a VM needs a person

     Raises the VM's "needs a person" signal with a one-line `reason`, for an agent that is stuck and
    wants a person to look. People who can see the VM see a "Needs you" badge on it in the web app, and
    the reason on the VM's page as a plain-text message from an agent, labelled with this key's label
    and id. Cove sends no notification.

    The caller needs the `attention:write` scope and the VM's SSH right. A caller without the right gets
    the same **404** an unknown VM gets.

    One signal per VM: a raise with a different reason replaces it, and a raise of the reason already
    shown moves its expiry and passes the signal to this key. It lasts 12 hours from the last raise
    (`[service.attention] expiry_secs`) and ends sooner when it is cleared, the VM stops, hibernates or
    is deleted, or this key is revoked. A raise on the same VM within 10 seconds of the last one, or the
    61st by one key within an hour, is **429**.

    The reason is refused with **422**, and nothing is stored, when it is empty after trimming, longer
    than 200 characters or 800 bytes, or holds a control character (a newline, tab or ESC included) or a
    Unicode format character (a bidi override or isolate, a zero-width character, the byte-order mark).
    The audit row names the key and the caller's address and holds the reason's length and a short hash,
    never the reason.

    Args:
        name (str):
        body (RaiseAttentionRequest): Request body for `PUT /api/vms/{name}/attention`.

            Deliberately not `Debug`: a derived `Debug` would print the text into any
            log line that formats the request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | RaiseOutcome | ScopeDeniedBody
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
        )
    ).parsed
