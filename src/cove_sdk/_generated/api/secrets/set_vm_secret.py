from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.scope_denied_body import ScopeDeniedBody
from ...models.set_secret_request import SetSecretRequest
from ...models.sudo_required_body import SudoRequiredBody
from ...types import Response


def _get_kwargs(
    name: str,
    key: str,
    *,
    body: SetSecretRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/vms/{name}/secrets/{key}".format(
            name=quote(str(name), safe=""),
            key=quote(str(key), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ApiError | SudoRequiredBody | CliTooOldBody | ScopeDeniedBody | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
        response_403 = ScopeDeniedBody.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = ApiError.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ApiError | SudoRequiredBody | CliTooOldBody | ScopeDeniedBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    name: str,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetSecretRequest,
) -> Response[Any | ApiError | SudoRequiredBody | CliTooOldBody | ScopeDeniedBody]:
    """Set a secret on a VM

     Insert-or-overwrite. Stores the value and, when the VM is running, pushes it to the VM at once, the
    same acked push `POST /vms/{name}/secrets/{key}/rotate` makes. The answer stays `204 No Content`;
    the `x-cove-secret-delivery` header reports the push as counts of VMs, `confirmed=1, unconfirmed=0,
    skipped=0, failed=0`: `confirmed` took the value, `unconfirmed` did not confirm it within 5 seconds
    (it may still arrive), `skipped` could not be reached, and `failed` was not tried because of an
    error on the server. A 204 means the value is stored, whatever the header says; no header means the
    server does not report delivery. A `setup_only` secret is not pushed, and counts nothing. A VM that
    is not running (stopped, hibernated) is sent nothing and takes the value at its next start, resume
    or wake, as does a VM whose push was not confirmed. A fresh create/claim picks it up the same way.

    A `file` secret appears inside the VM at `/run/cove/secrets/current/<key>` (tmpfs, mode 0400, root
    only); a `fifo` secret is a named pipe at the same path (mode 0600, root only). `current` is a link
    to a directory whose name changes every time the guest agent restarts, so always use the `current`
    path; on a VM whose image predates that link, the secret is in a randomly named directory under
    `/run/cove/secrets/`, and `ls /run/cove/secrets/*/<key>` finds it.

    `exposure` (`file` | `fifo` | `env`; left out, a stored secret keeps its exposure and `target_unit`,
    and a new one is a `file`) and `lifetime` (`persistent` | `setup_only` | `ttl`, default
    `persistent`) select how and how long the value stays reachable in the guest; `target_unit` is
    required when `exposure = env`, `ttl_seconds` when `lifetime = ttl`, and a non-empty `setup_tag`
    when `lifetime = setup_only`: a setup run (`POST /vms/{name}/exec-with-secrets` with the `setup_tag`
    selector) reads only the setup-only secrets of the tag it names, so one without a tag could never be
    read and is refused with **400** `validation_failed`, `field: setup_tag`.

    Returns **503** with `feature_disabled` when `[secrets] enabled = false`. A VM that does not exist,
    or is not visible to the caller, returns **404** (existence non-leak).

    Args:
        name (str):
        key (str):
        body (SetSecretRequest): Wire body for `POST /vms/{name}/secrets/{key}`.

            Mirrors `cove_api_client::wire_types::SetSecretRequest` exactly:
            base64-encoded value (so non-UTF8 binary survives JSON transport)
            + string-tagged exposure / lifetime split into sibling fields. The
              decoder maps these into the `cove-protocol` enums.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | ApiError | SudoRequiredBody | CliTooOldBody | ScopeDeniedBody]
    """

    kwargs = _get_kwargs(
        name=name,
        key=key,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    name: str,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetSecretRequest,
) -> Any | ApiError | SudoRequiredBody | CliTooOldBody | ScopeDeniedBody | None:
    """Set a secret on a VM

     Insert-or-overwrite. Stores the value and, when the VM is running, pushes it to the VM at once, the
    same acked push `POST /vms/{name}/secrets/{key}/rotate` makes. The answer stays `204 No Content`;
    the `x-cove-secret-delivery` header reports the push as counts of VMs, `confirmed=1, unconfirmed=0,
    skipped=0, failed=0`: `confirmed` took the value, `unconfirmed` did not confirm it within 5 seconds
    (it may still arrive), `skipped` could not be reached, and `failed` was not tried because of an
    error on the server. A 204 means the value is stored, whatever the header says; no header means the
    server does not report delivery. A `setup_only` secret is not pushed, and counts nothing. A VM that
    is not running (stopped, hibernated) is sent nothing and takes the value at its next start, resume
    or wake, as does a VM whose push was not confirmed. A fresh create/claim picks it up the same way.

    A `file` secret appears inside the VM at `/run/cove/secrets/current/<key>` (tmpfs, mode 0400, root
    only); a `fifo` secret is a named pipe at the same path (mode 0600, root only). `current` is a link
    to a directory whose name changes every time the guest agent restarts, so always use the `current`
    path; on a VM whose image predates that link, the secret is in a randomly named directory under
    `/run/cove/secrets/`, and `ls /run/cove/secrets/*/<key>` finds it.

    `exposure` (`file` | `fifo` | `env`; left out, a stored secret keeps its exposure and `target_unit`,
    and a new one is a `file`) and `lifetime` (`persistent` | `setup_only` | `ttl`, default
    `persistent`) select how and how long the value stays reachable in the guest; `target_unit` is
    required when `exposure = env`, `ttl_seconds` when `lifetime = ttl`, and a non-empty `setup_tag`
    when `lifetime = setup_only`: a setup run (`POST /vms/{name}/exec-with-secrets` with the `setup_tag`
    selector) reads only the setup-only secrets of the tag it names, so one without a tag could never be
    read and is refused with **400** `validation_failed`, `field: setup_tag`.

    Returns **503** with `feature_disabled` when `[secrets] enabled = false`. A VM that does not exist,
    or is not visible to the caller, returns **404** (existence non-leak).

    Args:
        name (str):
        key (str):
        body (SetSecretRequest): Wire body for `POST /vms/{name}/secrets/{key}`.

            Mirrors `cove_api_client::wire_types::SetSecretRequest` exactly:
            base64-encoded value (so non-UTF8 binary survives JSON transport)
            + string-tagged exposure / lifetime split into sibling fields. The
              decoder maps these into the `cove-protocol` enums.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | ApiError | SudoRequiredBody | CliTooOldBody | ScopeDeniedBody
    """

    return sync_detailed(
        name=name,
        key=key,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    name: str,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetSecretRequest,
) -> Response[Any | ApiError | SudoRequiredBody | CliTooOldBody | ScopeDeniedBody]:
    """Set a secret on a VM

     Insert-or-overwrite. Stores the value and, when the VM is running, pushes it to the VM at once, the
    same acked push `POST /vms/{name}/secrets/{key}/rotate` makes. The answer stays `204 No Content`;
    the `x-cove-secret-delivery` header reports the push as counts of VMs, `confirmed=1, unconfirmed=0,
    skipped=0, failed=0`: `confirmed` took the value, `unconfirmed` did not confirm it within 5 seconds
    (it may still arrive), `skipped` could not be reached, and `failed` was not tried because of an
    error on the server. A 204 means the value is stored, whatever the header says; no header means the
    server does not report delivery. A `setup_only` secret is not pushed, and counts nothing. A VM that
    is not running (stopped, hibernated) is sent nothing and takes the value at its next start, resume
    or wake, as does a VM whose push was not confirmed. A fresh create/claim picks it up the same way.

    A `file` secret appears inside the VM at `/run/cove/secrets/current/<key>` (tmpfs, mode 0400, root
    only); a `fifo` secret is a named pipe at the same path (mode 0600, root only). `current` is a link
    to a directory whose name changes every time the guest agent restarts, so always use the `current`
    path; on a VM whose image predates that link, the secret is in a randomly named directory under
    `/run/cove/secrets/`, and `ls /run/cove/secrets/*/<key>` finds it.

    `exposure` (`file` | `fifo` | `env`; left out, a stored secret keeps its exposure and `target_unit`,
    and a new one is a `file`) and `lifetime` (`persistent` | `setup_only` | `ttl`, default
    `persistent`) select how and how long the value stays reachable in the guest; `target_unit` is
    required when `exposure = env`, `ttl_seconds` when `lifetime = ttl`, and a non-empty `setup_tag`
    when `lifetime = setup_only`: a setup run (`POST /vms/{name}/exec-with-secrets` with the `setup_tag`
    selector) reads only the setup-only secrets of the tag it names, so one without a tag could never be
    read and is refused with **400** `validation_failed`, `field: setup_tag`.

    Returns **503** with `feature_disabled` when `[secrets] enabled = false`. A VM that does not exist,
    or is not visible to the caller, returns **404** (existence non-leak).

    Args:
        name (str):
        key (str):
        body (SetSecretRequest): Wire body for `POST /vms/{name}/secrets/{key}`.

            Mirrors `cove_api_client::wire_types::SetSecretRequest` exactly:
            base64-encoded value (so non-UTF8 binary survives JSON transport)
            + string-tagged exposure / lifetime split into sibling fields. The
              decoder maps these into the `cove-protocol` enums.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | ApiError | SudoRequiredBody | CliTooOldBody | ScopeDeniedBody]
    """

    kwargs = _get_kwargs(
        name=name,
        key=key,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    name: str,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetSecretRequest,
) -> Any | ApiError | SudoRequiredBody | CliTooOldBody | ScopeDeniedBody | None:
    """Set a secret on a VM

     Insert-or-overwrite. Stores the value and, when the VM is running, pushes it to the VM at once, the
    same acked push `POST /vms/{name}/secrets/{key}/rotate` makes. The answer stays `204 No Content`;
    the `x-cove-secret-delivery` header reports the push as counts of VMs, `confirmed=1, unconfirmed=0,
    skipped=0, failed=0`: `confirmed` took the value, `unconfirmed` did not confirm it within 5 seconds
    (it may still arrive), `skipped` could not be reached, and `failed` was not tried because of an
    error on the server. A 204 means the value is stored, whatever the header says; no header means the
    server does not report delivery. A `setup_only` secret is not pushed, and counts nothing. A VM that
    is not running (stopped, hibernated) is sent nothing and takes the value at its next start, resume
    or wake, as does a VM whose push was not confirmed. A fresh create/claim picks it up the same way.

    A `file` secret appears inside the VM at `/run/cove/secrets/current/<key>` (tmpfs, mode 0400, root
    only); a `fifo` secret is a named pipe at the same path (mode 0600, root only). `current` is a link
    to a directory whose name changes every time the guest agent restarts, so always use the `current`
    path; on a VM whose image predates that link, the secret is in a randomly named directory under
    `/run/cove/secrets/`, and `ls /run/cove/secrets/*/<key>` finds it.

    `exposure` (`file` | `fifo` | `env`; left out, a stored secret keeps its exposure and `target_unit`,
    and a new one is a `file`) and `lifetime` (`persistent` | `setup_only` | `ttl`, default
    `persistent`) select how and how long the value stays reachable in the guest; `target_unit` is
    required when `exposure = env`, `ttl_seconds` when `lifetime = ttl`, and a non-empty `setup_tag`
    when `lifetime = setup_only`: a setup run (`POST /vms/{name}/exec-with-secrets` with the `setup_tag`
    selector) reads only the setup-only secrets of the tag it names, so one without a tag could never be
    read and is refused with **400** `validation_failed`, `field: setup_tag`.

    Returns **503** with `feature_disabled` when `[secrets] enabled = false`. A VM that does not exist,
    or is not visible to the caller, returns **404** (existence non-leak).

    Args:
        name (str):
        key (str):
        body (SetSecretRequest): Wire body for `POST /vms/{name}/secrets/{key}`.

            Mirrors `cove_api_client::wire_types::SetSecretRequest` exactly:
            base64-encoded value (so non-UTF8 binary survives JSON transport)
            + string-tagged exposure / lifetime split into sibling fields. The
              decoder maps these into the `cove-protocol` enums.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | ApiError | SudoRequiredBody | CliTooOldBody | ScopeDeniedBody
    """

    return (
        await asyncio_detailed(
            name=name,
            key=key,
            client=client,
            body=body,
        )
    ).parsed
