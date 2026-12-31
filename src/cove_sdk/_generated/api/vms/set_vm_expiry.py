from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.scope_denied_body import ScopeDeniedBody
from ...models.sudo_required_body import SudoRequiredBody
from ...models.update_ttl_policy_request import UpdateTtlPolicyRequest
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: UpdateTtlPolicyRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/vms/{name}/expiry".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ApiError | ScopeDeniedBody | SudoRequiredBody | CliTooOldBody | None:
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

        def _parse_response_403(data: object) -> ApiError | ScopeDeniedBody:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_vm_expiry_forbidden_response_type_0 = (
                    ScopeDeniedBody.from_dict(data)
                )

                return componentsschemas_vm_expiry_forbidden_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_vm_expiry_forbidden_response_type_1 = ApiError.from_dict(
                data
            )

            return componentsschemas_vm_expiry_forbidden_response_type_1

        response_403 = _parse_response_403(response.json())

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
) -> Response[Any | ApiError | ScopeDeniedBody | SudoRequiredBody | CliTooOldBody]:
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
    body: UpdateTtlPolicyRequest,
) -> Response[Any | ApiError | ScopeDeniedBody | SudoRequiredBody | CliTooOldBody]:
    """Set the VM's expiry policy

     Replaces the VM's expiry (auto-destroy) policy — how long after stopping the VM is deleted, and/or a
    maximum total lifetime from creation. Takes effect immediately for the running expiry sweeper.

    A change that brings the VM's deletion forward (a shorter delete-after-stop, or a lifetime added or
    moved earlier) needs a recent sign-in: without one it answers 401 `sudo_required`. It also needs the
    right to delete the VM (the owner, an administrator or a team admin; an agent's restricted token
    only on a VM it created): anyone else who may edit the expiry, such as a collaborator, answers 403
    `vm_access_denied`, naming who may. Keeping, lengthening or removing either rule needs neither.

    `policy` replaces both halves of the rule, so a client that showed somebody the rule and lets them
    change one half would undo what another person changed in the other half meanwhile. Send the rule
    that was shown as `seen_ttl_policy` (`null` for having seen none): if the VM holds another by now,
    nothing is saved and the answer is 409 `expiry_changed`. A request without the field is not
    compared, as before: the last change wins.

    A lifetime counts from the VM's creation (or its claim from the pool), not from this call, and a
    delete-after-stop from its last stop. A rule in `policy` that is over already is not saved, because
    it would delete the VM with its disk at once: a lifetime shorter than the VM's age, or, on a stopped
    VM, a wait shorter than the time since the stop, or an immediate delete. It answers 409
    `expiry_already_over`. To delete the VM, delete it.

    Named `setVmExpiry` rather than `updateTtlPolicy` — the public surface says `expiry` instead of the
    jargon `TTL`, and `set` matches the sibling wire-policy operations (`setVmTag`, `setUserSecret`)
    rather than inventing a second update verb. `POST /api/vms/{name}/ttl-policy` has been removed, not
    aliased — it answers 404. Call `POST /api/vms/{name}/expiry` instead.

    Args:
        name (str):
        body (UpdateTtlPolicyRequest): POST /vms/{name}/expiry request body. Carries exactly one
            of `policy`
            (replace the whole policy) and `expires_in` (set only the expiry, counted
            from now). A server older than `expires_in` refuses a body without
            `policy` rather than misreading it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | ApiError | ScopeDeniedBody | ApiError | SudoRequiredBody | CliTooOldBody]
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
    body: UpdateTtlPolicyRequest,
) -> Any | ApiError | ScopeDeniedBody | SudoRequiredBody | CliTooOldBody | None:
    """Set the VM's expiry policy

     Replaces the VM's expiry (auto-destroy) policy — how long after stopping the VM is deleted, and/or a
    maximum total lifetime from creation. Takes effect immediately for the running expiry sweeper.

    A change that brings the VM's deletion forward (a shorter delete-after-stop, or a lifetime added or
    moved earlier) needs a recent sign-in: without one it answers 401 `sudo_required`. It also needs the
    right to delete the VM (the owner, an administrator or a team admin; an agent's restricted token
    only on a VM it created): anyone else who may edit the expiry, such as a collaborator, answers 403
    `vm_access_denied`, naming who may. Keeping, lengthening or removing either rule needs neither.

    `policy` replaces both halves of the rule, so a client that showed somebody the rule and lets them
    change one half would undo what another person changed in the other half meanwhile. Send the rule
    that was shown as `seen_ttl_policy` (`null` for having seen none): if the VM holds another by now,
    nothing is saved and the answer is 409 `expiry_changed`. A request without the field is not
    compared, as before: the last change wins.

    A lifetime counts from the VM's creation (or its claim from the pool), not from this call, and a
    delete-after-stop from its last stop. A rule in `policy` that is over already is not saved, because
    it would delete the VM with its disk at once: a lifetime shorter than the VM's age, or, on a stopped
    VM, a wait shorter than the time since the stop, or an immediate delete. It answers 409
    `expiry_already_over`. To delete the VM, delete it.

    Named `setVmExpiry` rather than `updateTtlPolicy` — the public surface says `expiry` instead of the
    jargon `TTL`, and `set` matches the sibling wire-policy operations (`setVmTag`, `setUserSecret`)
    rather than inventing a second update verb. `POST /api/vms/{name}/ttl-policy` has been removed, not
    aliased — it answers 404. Call `POST /api/vms/{name}/expiry` instead.

    Args:
        name (str):
        body (UpdateTtlPolicyRequest): POST /vms/{name}/expiry request body. Carries exactly one
            of `policy`
            (replace the whole policy) and `expires_in` (set only the expiry, counted
            from now). A server older than `expires_in` refuses a body without
            `policy` rather than misreading it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | ApiError | ScopeDeniedBody | ApiError | SudoRequiredBody | CliTooOldBody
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
    body: UpdateTtlPolicyRequest,
) -> Response[Any | ApiError | ScopeDeniedBody | SudoRequiredBody | CliTooOldBody]:
    """Set the VM's expiry policy

     Replaces the VM's expiry (auto-destroy) policy — how long after stopping the VM is deleted, and/or a
    maximum total lifetime from creation. Takes effect immediately for the running expiry sweeper.

    A change that brings the VM's deletion forward (a shorter delete-after-stop, or a lifetime added or
    moved earlier) needs a recent sign-in: without one it answers 401 `sudo_required`. It also needs the
    right to delete the VM (the owner, an administrator or a team admin; an agent's restricted token
    only on a VM it created): anyone else who may edit the expiry, such as a collaborator, answers 403
    `vm_access_denied`, naming who may. Keeping, lengthening or removing either rule needs neither.

    `policy` replaces both halves of the rule, so a client that showed somebody the rule and lets them
    change one half would undo what another person changed in the other half meanwhile. Send the rule
    that was shown as `seen_ttl_policy` (`null` for having seen none): if the VM holds another by now,
    nothing is saved and the answer is 409 `expiry_changed`. A request without the field is not
    compared, as before: the last change wins.

    A lifetime counts from the VM's creation (or its claim from the pool), not from this call, and a
    delete-after-stop from its last stop. A rule in `policy` that is over already is not saved, because
    it would delete the VM with its disk at once: a lifetime shorter than the VM's age, or, on a stopped
    VM, a wait shorter than the time since the stop, or an immediate delete. It answers 409
    `expiry_already_over`. To delete the VM, delete it.

    Named `setVmExpiry` rather than `updateTtlPolicy` — the public surface says `expiry` instead of the
    jargon `TTL`, and `set` matches the sibling wire-policy operations (`setVmTag`, `setUserSecret`)
    rather than inventing a second update verb. `POST /api/vms/{name}/ttl-policy` has been removed, not
    aliased — it answers 404. Call `POST /api/vms/{name}/expiry` instead.

    Args:
        name (str):
        body (UpdateTtlPolicyRequest): POST /vms/{name}/expiry request body. Carries exactly one
            of `policy`
            (replace the whole policy) and `expires_in` (set only the expiry, counted
            from now). A server older than `expires_in` refuses a body without
            `policy` rather than misreading it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError | ApiError | ScopeDeniedBody | ApiError | SudoRequiredBody | CliTooOldBody]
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
    body: UpdateTtlPolicyRequest,
) -> Any | ApiError | ScopeDeniedBody | SudoRequiredBody | CliTooOldBody | None:
    """Set the VM's expiry policy

     Replaces the VM's expiry (auto-destroy) policy — how long after stopping the VM is deleted, and/or a
    maximum total lifetime from creation. Takes effect immediately for the running expiry sweeper.

    A change that brings the VM's deletion forward (a shorter delete-after-stop, or a lifetime added or
    moved earlier) needs a recent sign-in: without one it answers 401 `sudo_required`. It also needs the
    right to delete the VM (the owner, an administrator or a team admin; an agent's restricted token
    only on a VM it created): anyone else who may edit the expiry, such as a collaborator, answers 403
    `vm_access_denied`, naming who may. Keeping, lengthening or removing either rule needs neither.

    `policy` replaces both halves of the rule, so a client that showed somebody the rule and lets them
    change one half would undo what another person changed in the other half meanwhile. Send the rule
    that was shown as `seen_ttl_policy` (`null` for having seen none): if the VM holds another by now,
    nothing is saved and the answer is 409 `expiry_changed`. A request without the field is not
    compared, as before: the last change wins.

    A lifetime counts from the VM's creation (or its claim from the pool), not from this call, and a
    delete-after-stop from its last stop. A rule in `policy` that is over already is not saved, because
    it would delete the VM with its disk at once: a lifetime shorter than the VM's age, or, on a stopped
    VM, a wait shorter than the time since the stop, or an immediate delete. It answers 409
    `expiry_already_over`. To delete the VM, delete it.

    Named `setVmExpiry` rather than `updateTtlPolicy` — the public surface says `expiry` instead of the
    jargon `TTL`, and `set` matches the sibling wire-policy operations (`setVmTag`, `setUserSecret`)
    rather than inventing a second update verb. `POST /api/vms/{name}/ttl-policy` has been removed, not
    aliased — it answers 404. Call `POST /api/vms/{name}/expiry` instead.

    Args:
        name (str):
        body (UpdateTtlPolicyRequest): POST /vms/{name}/expiry request body. Carries exactly one
            of `policy`
            (replace the whole policy) and `expires_in` (set only the expiry, counted
            from now). A server older than `expires_in` refuses a body without
            `policy` rather than misreading it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError | ApiError | ScopeDeniedBody | ApiError | SudoRequiredBody | CliTooOldBody
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
        )
    ).parsed
