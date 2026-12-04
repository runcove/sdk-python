from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.trust_test_request import TrustTestRequest
from ...models.trust_test_response import TrustTestResponse
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: TrustTestRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/admin/trust/{name}/test".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | TrustTestResponse | None:
    if response.status_code == 200:
        response_200 = TrustTestResponse.from_dict(response.json())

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
) -> Response[ApiError | CliTooOldBody | TrustTestResponse]:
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
    body: TrustTestRequest,
) -> Response[ApiError | CliTooOldBody | TrustTestResponse]:
    """Explain whether a job token would sign in under a policy

     Runs every check the exchange runs on a job's identity token against the policy `name`, and answers
    one verdict each: the token's form, the issuer's published key, the signature, issuer, audience,
    expiry, repository and owner ids, ref, event, workflow and environment, and whether the token was
    already exchanged. It records nothing and spends nothing: the token still works afterwards. The
    token is checked against the issuer's real published keys, so it must be a genuine job token, and it
    is not stored or logged.

    Args:
        name (str):
        body (TrustTestRequest): `POST /api/admin/trust/{name}/test` request body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | TrustTestResponse]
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
    body: TrustTestRequest,
) -> ApiError | CliTooOldBody | TrustTestResponse | None:
    """Explain whether a job token would sign in under a policy

     Runs every check the exchange runs on a job's identity token against the policy `name`, and answers
    one verdict each: the token's form, the issuer's published key, the signature, issuer, audience,
    expiry, repository and owner ids, ref, event, workflow and environment, and whether the token was
    already exchanged. It records nothing and spends nothing: the token still works afterwards. The
    token is checked against the issuer's real published keys, so it must be a genuine job token, and it
    is not stored or logged.

    Args:
        name (str):
        body (TrustTestRequest): `POST /api/admin/trust/{name}/test` request body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | TrustTestResponse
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
    body: TrustTestRequest,
) -> Response[ApiError | CliTooOldBody | TrustTestResponse]:
    """Explain whether a job token would sign in under a policy

     Runs every check the exchange runs on a job's identity token against the policy `name`, and answers
    one verdict each: the token's form, the issuer's published key, the signature, issuer, audience,
    expiry, repository and owner ids, ref, event, workflow and environment, and whether the token was
    already exchanged. It records nothing and spends nothing: the token still works afterwards. The
    token is checked against the issuer's real published keys, so it must be a genuine job token, and it
    is not stored or logged.

    Args:
        name (str):
        body (TrustTestRequest): `POST /api/admin/trust/{name}/test` request body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | TrustTestResponse]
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
    body: TrustTestRequest,
) -> ApiError | CliTooOldBody | TrustTestResponse | None:
    """Explain whether a job token would sign in under a policy

     Runs every check the exchange runs on a job's identity token against the policy `name`, and answers
    one verdict each: the token's form, the issuer's published key, the signature, issuer, audience,
    expiry, repository and owner ids, ref, event, workflow and environment, and whether the token was
    already exchanged. It records nothing and spends nothing: the token still works afterwards. The
    token is checked against the issuer's real published keys, so it must be a genuine job token, and it
    is not stored or logged.

    Args:
        name (str):
        body (TrustTestRequest): `POST /api/admin/trust/{name}/test` request body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | TrustTestResponse
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
        )
    ).parsed
