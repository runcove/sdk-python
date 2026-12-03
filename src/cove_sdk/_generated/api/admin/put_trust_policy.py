from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.sudo_required_body import SudoRequiredBody
from ...models.trust_add_request import TrustAddRequest
from ...models.trust_add_response import TrustAddResponse
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: TrustAddRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/admin/trust/{name}".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SudoRequiredBody | CliTooOldBody | TrustAddResponse | None:
    if response.status_code == 200:
        response_200 = TrustAddResponse.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = TrustAddResponse.from_dict(response.json())

        return response_201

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
        response_403 = ApiError.from_dict(response.json())

        return response_403

    if response.status_code == 422:
        response_422 = ApiError.from_dict(response.json())

        return response_422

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
) -> Response[ApiError | SudoRequiredBody | CliTooOldBody | TrustAddResponse]:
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
    body: TrustAddRequest,
) -> Response[ApiError | SudoRequiredBody | CliTooOldBody | TrustAddResponse]:
    """Add or replace a CI trust policy

     Adds the policy `name`, or with `replace: true` swaps it for the one of that name: a policy is
    replaced, never edited, and the CI sign-ins made under the old one end with it. Without `replace`,
    an existing name is refused.

    A job is trusted by the **ids** the provider puts in its signed token: the repository's and its
    owner's. `repo` (`owner/name`) is looked up through the provider's public API for them (a private
    repository needs `repo_id` and `owner_id` instead); the name is kept for display only, so a
    repository deleted and re-created under the old name is not trusted. Refs are exact unless
    `allow_wildcards` allows a trailing `*`; a plain GitHub `pull_request` needs `allow_pull_request`,
    and Forgejo, Gitea and GitLab pull or merge requests never sign in. `pull_request_target` and
    `workflow_run` never sign in. Only a run somebody with write access started signs in by default
    (`push`, `workflow_dispatch`, `schedule` and `release`; on GitLab `push`, `web`, `schedule` and
    `api`): other events, such as a comment or an issue, are refused unless `allow_events` names them,
    except the events that never sign in. The owner is a service identity (`svc:<name>`) that already
    exists, through a service key: it owns what the job creates and is charged for it. The sign-in lasts
    `ttl_secs` (900 to 3600), is never renewed, and holds the role's scopes with no admin or sharing
    scope, and no deletion beyond what it created itself.

    Audited as `ci_trust.added` or `ci_trust.replaced`.

    Args:
        name (str):
        body (TrustAddRequest): `PUT /api/admin/trust/{name}` request body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | SudoRequiredBody | CliTooOldBody | TrustAddResponse]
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
    body: TrustAddRequest,
) -> ApiError | SudoRequiredBody | CliTooOldBody | TrustAddResponse | None:
    """Add or replace a CI trust policy

     Adds the policy `name`, or with `replace: true` swaps it for the one of that name: a policy is
    replaced, never edited, and the CI sign-ins made under the old one end with it. Without `replace`,
    an existing name is refused.

    A job is trusted by the **ids** the provider puts in its signed token: the repository's and its
    owner's. `repo` (`owner/name`) is looked up through the provider's public API for them (a private
    repository needs `repo_id` and `owner_id` instead); the name is kept for display only, so a
    repository deleted and re-created under the old name is not trusted. Refs are exact unless
    `allow_wildcards` allows a trailing `*`; a plain GitHub `pull_request` needs `allow_pull_request`,
    and Forgejo, Gitea and GitLab pull or merge requests never sign in. `pull_request_target` and
    `workflow_run` never sign in. Only a run somebody with write access started signs in by default
    (`push`, `workflow_dispatch`, `schedule` and `release`; on GitLab `push`, `web`, `schedule` and
    `api`): other events, such as a comment or an issue, are refused unless `allow_events` names them,
    except the events that never sign in. The owner is a service identity (`svc:<name>`) that already
    exists, through a service key: it owns what the job creates and is charged for it. The sign-in lasts
    `ttl_secs` (900 to 3600), is never renewed, and holds the role's scopes with no admin or sharing
    scope, and no deletion beyond what it created itself.

    Audited as `ci_trust.added` or `ci_trust.replaced`.

    Args:
        name (str):
        body (TrustAddRequest): `PUT /api/admin/trust/{name}` request body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | SudoRequiredBody | CliTooOldBody | TrustAddResponse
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
    body: TrustAddRequest,
) -> Response[ApiError | SudoRequiredBody | CliTooOldBody | TrustAddResponse]:
    """Add or replace a CI trust policy

     Adds the policy `name`, or with `replace: true` swaps it for the one of that name: a policy is
    replaced, never edited, and the CI sign-ins made under the old one end with it. Without `replace`,
    an existing name is refused.

    A job is trusted by the **ids** the provider puts in its signed token: the repository's and its
    owner's. `repo` (`owner/name`) is looked up through the provider's public API for them (a private
    repository needs `repo_id` and `owner_id` instead); the name is kept for display only, so a
    repository deleted and re-created under the old name is not trusted. Refs are exact unless
    `allow_wildcards` allows a trailing `*`; a plain GitHub `pull_request` needs `allow_pull_request`,
    and Forgejo, Gitea and GitLab pull or merge requests never sign in. `pull_request_target` and
    `workflow_run` never sign in. Only a run somebody with write access started signs in by default
    (`push`, `workflow_dispatch`, `schedule` and `release`; on GitLab `push`, `web`, `schedule` and
    `api`): other events, such as a comment or an issue, are refused unless `allow_events` names them,
    except the events that never sign in. The owner is a service identity (`svc:<name>`) that already
    exists, through a service key: it owns what the job creates and is charged for it. The sign-in lasts
    `ttl_secs` (900 to 3600), is never renewed, and holds the role's scopes with no admin or sharing
    scope, and no deletion beyond what it created itself.

    Audited as `ci_trust.added` or `ci_trust.replaced`.

    Args:
        name (str):
        body (TrustAddRequest): `PUT /api/admin/trust/{name}` request body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | SudoRequiredBody | CliTooOldBody | TrustAddResponse]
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
    body: TrustAddRequest,
) -> ApiError | SudoRequiredBody | CliTooOldBody | TrustAddResponse | None:
    """Add or replace a CI trust policy

     Adds the policy `name`, or with `replace: true` swaps it for the one of that name: a policy is
    replaced, never edited, and the CI sign-ins made under the old one end with it. Without `replace`,
    an existing name is refused.

    A job is trusted by the **ids** the provider puts in its signed token: the repository's and its
    owner's. `repo` (`owner/name`) is looked up through the provider's public API for them (a private
    repository needs `repo_id` and `owner_id` instead); the name is kept for display only, so a
    repository deleted and re-created under the old name is not trusted. Refs are exact unless
    `allow_wildcards` allows a trailing `*`; a plain GitHub `pull_request` needs `allow_pull_request`,
    and Forgejo, Gitea and GitLab pull or merge requests never sign in. `pull_request_target` and
    `workflow_run` never sign in. Only a run somebody with write access started signs in by default
    (`push`, `workflow_dispatch`, `schedule` and `release`; on GitLab `push`, `web`, `schedule` and
    `api`): other events, such as a comment or an issue, are refused unless `allow_events` names them,
    except the events that never sign in. The owner is a service identity (`svc:<name>`) that already
    exists, through a service key: it owns what the job creates and is charged for it. The sign-in lasts
    `ttl_secs` (900 to 3600), is never renewed, and holds the role's scopes with no admin or sharing
    scope, and no deletion beyond what it created itself.

    Audited as `ci_trust.added` or `ci_trust.replaced`.

    Args:
        name (str):
        body (TrustAddRequest): `PUT /api/admin/trust/{name}` request body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | SudoRequiredBody | CliTooOldBody | TrustAddResponse
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
        )
    ).parsed
