from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.offboard_user_report import OffboardUserReport
from ...models.offboard_user_request import OffboardUserRequest
from ...models.sudo_required_body import SudoRequiredBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    username: str,
    *,
    body: OffboardUserRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/admin/users/{username}/offboard".format(
            username=quote(str(username), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SudoRequiredBody | CliTooOldBody | OffboardUserReport | None:
    if response.status_code == 200:
        response_200 = OffboardUserReport.from_dict(response.json())

        return response_200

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
) -> Response[ApiError | SudoRequiredBody | CliTooOldBody | OffboardUserReport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    username: str,
    *,
    client: AuthenticatedClient | Client,
    body: OffboardUserRequest | Unset = UNSET,
) -> Response[ApiError | SudoRequiredBody | CliTooOldBody | OffboardUserReport]:
    """Offboard one person

     Ends everything one person holds in Cove and reports each item. First, in one transaction: every CLI
    session, connected app and service key bound to them, every direct share to them on any VM (their
    Warpgate access to it is then dropped, retried until Warpgate confirms it), every personal and admin
    API key they own, and every webhook subscription they own, of any scope, which is disabled with
    reason `owner-offboarded` (its deliveries not yet sent are dropped, and it cannot be re-enabled,
    changed or replayed). A CLI session Warpgate cannot delete still works: it is listed in
    `cli_sessions_failed`, a failed item. If any of the Cove-side changes fails, none of it lands and
    the call fails. Only an administrator can offboard, and only a person: a `svc:` or `team:` name is
    404. Then, one item at a time: first Cove's own Warpgate role for them (the one Cove binds to their
    VMs' targets) is deleted (`warpgate_role`), which unbinds those targets; the targets stay, and no
    other role is touched, even one whose only member is them. No such role is `not_found`, and a role
    that could not be found or deleted is a failed item. Then, belt and braces, every SSH public key of
    theirs at Warpgate is deleted (`ssh_keys_deleted`), every Warpgate ticket in their name on a target
    this Cove instance owns, whatever minted it, and every port invite they minted on any VM this
    instance owns, including one on a VM someone else owns (a ticket in the owner's name, found by the
    `vm.invite.created` audit row naming them), is deleted (`tickets_deleted`; on a Warpgate shared with
    other Cove instances, a ticket of theirs on another instance's target is left and counted in
    `tickets_left_on_other_instances`, not a failed item), and every live Warpgate session of theirs is
    closed, on every target: the shell, the web UI and each VM (`sessions_closed`), since a key or a
    ticket signs in without the identity provider and an open session never asks it again. A session
    open until the close could add a key or mint a ticket, so keys, tickets and sessions are handled
    again until a pass finds nothing new, three passes at most; every pass's items are reported, and a
    list still finding new ones in the third pass gets a failed `*` entry. Last their Warpgate user is
    deleted (`warpgate_user`), which takes their Warpgate roles, user API tokens, passwords, one-time
    codes and certificates with it, each of which signs in without the identity provider; Warpgate
    having no such user is reported as `not_found`, not a failure. Warpgate deletes every ticket in a
    user's name with the user, so their tickets are listed again first: while any is on a target another
    Cove instance owns, or gives no target id, or the listing fails, the user is kept and is a failed
    item saying why (that instance's offboarding removes its own tickets; then run the call again). A
    kept user keeps its password, user API tokens, one-time codes and certificates, since another
    instance still uses it, but the person is taken out of every Warpgate role bound to a target this
    instance owns (only the membership: the role and its target bindings are not changed), and their
    sessions are closed once more; the `warpgate_user` error names each role taken away, and those that
    also covered another instance's targets, so that instance's operator can grant them again. A
    Warpgate admin role is never taken away: a kept user who holds one, or whose admin roles could not
    be listed, gets `warpgate_admin_roles_error`, a failed item naming it, since with it they can still
    give themselves access to this instance's targets and a Warpgate admin must remove it. A user that
    could not be deleted is a failed item too; so is, deleting nothing, the user that owns Cove's own
    Warpgate token, or a name several users share regardless of case. A Warpgate user whose name differs
    only in letter case from the offboarded name and is another live Cove user's is left alone, with its
    keys, tickets and sessions, and `warpgate_user` is a failed item naming it; so it is when that could
    not be checked. The credential step then runs once more, so a key, webhook or share such a session
    created in between is ended and reported too; if that sweep fails, `second_sweep_error` says why, a
    failed item. Then they are removed from every team they belong to, every secret in their own (user)
    scope is deleted (team, project and VM secrets stay with the team, project or VM), and every VM they
    own is stopped, under its lifecycle lock and as read again under it: one in the middle of a
    transition then is not touched and is a failed item. VMs are never deleted or reassigned. On a host
    with the secrets feature off, the user's stored secrets are still removed from the store (a dry run
    lists them) and `secrets_kept` says the feature is off; with none stored the list is empty, which is
    not a failed item. A failure of one of these items is reported in its entry and does not stop the
    others, so the response is 200 even when some items failed; run the call again to retry them. A
    failed item is an entry with `ok` false, a VM whose `outcome` is `failed`, a `warpgate_role` or
    `warpgate_user` whose `outcome` is `failed`, any `cli_sessions_failed` entry, a
    `second_sweep_error`, or a `warpgate_admin_roles_error`.

    With `{"dry_run": true}` the response is the same report and nothing is changed: no record, no write
    to Warpgate (it only names the Warpgate role and user it would delete, lists their keys, tickets and
    sessions, and for a kept user names the roles it would take them out of and their admin roles), no
    VM stopped. A real run is an empty body or `{"dry_run": false}` sent as `application/json`; anything
    else (no `dry_run`, a non-boolean one, another field, a non-object, a body without a JSON content
    type) is 400 `validation_failed` and nothing runs. Every call, the dry run included, writes one
    `user.offboarded` audit row: the administrator, the sudo context, the size of each list, the
    Warpgate ids ended and the number of failed items.

    The credential transaction also shuts the person out of Cove (`disabled` in the report; a dry run
    says it would): from its commit on, every request they make, through any listener, is refused with
    403 `user_disabled`, and nothing that would hand them a credential or a way in (an API key, a
    webhook, a share, a team membership, a service key bound to them, a CLI or connect ticket, an SSH
    key, a connected app, a VM) is created, whoever asks; a request already in flight is refused once it
    reaches its own write. Signing in through the identity provider again gives them a new Warpgate
    user, which Cove refuses the same way, and Cove sets up no Warpgate role for them while they own
    VMs. `POST /api/admin/users/{username}/enable` lets them back in. Remove them from the identity
    provider too, as defence in depth. Offboarding yourself is refused (422 `validation_failed`): it
    would shut you out; so is offboarding the last administrator who is not disabled. `POST
    /api/admin/users/{username}/revoke-sessions` is the credential-only subset.

    Sudo-gated: it runs only from a session with a fresh login (SSH, the web UI or the Unix socket).
    Every API key, an admin key included, gets 401 `sudo_required`.

    Args:
        username (str):
        body (OffboardUserRequest | Unset): `POST /api/admin/users/{username}/offboard` request
            body. An absent body
            means `{"dry_run": false}`; a body must carry `dry_run`. An unknown field
            is refused, so a misspelt `dry_run` can never run the real offboarding.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | SudoRequiredBody | CliTooOldBody | OffboardUserReport]
    """

    kwargs = _get_kwargs(
        username=username,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    username: str,
    *,
    client: AuthenticatedClient | Client,
    body: OffboardUserRequest | Unset = UNSET,
) -> ApiError | SudoRequiredBody | CliTooOldBody | OffboardUserReport | None:
    """Offboard one person

     Ends everything one person holds in Cove and reports each item. First, in one transaction: every CLI
    session, connected app and service key bound to them, every direct share to them on any VM (their
    Warpgate access to it is then dropped, retried until Warpgate confirms it), every personal and admin
    API key they own, and every webhook subscription they own, of any scope, which is disabled with
    reason `owner-offboarded` (its deliveries not yet sent are dropped, and it cannot be re-enabled,
    changed or replayed). A CLI session Warpgate cannot delete still works: it is listed in
    `cli_sessions_failed`, a failed item. If any of the Cove-side changes fails, none of it lands and
    the call fails. Only an administrator can offboard, and only a person: a `svc:` or `team:` name is
    404. Then, one item at a time: first Cove's own Warpgate role for them (the one Cove binds to their
    VMs' targets) is deleted (`warpgate_role`), which unbinds those targets; the targets stay, and no
    other role is touched, even one whose only member is them. No such role is `not_found`, and a role
    that could not be found or deleted is a failed item. Then, belt and braces, every SSH public key of
    theirs at Warpgate is deleted (`ssh_keys_deleted`), every Warpgate ticket in their name on a target
    this Cove instance owns, whatever minted it, and every port invite they minted on any VM this
    instance owns, including one on a VM someone else owns (a ticket in the owner's name, found by the
    `vm.invite.created` audit row naming them), is deleted (`tickets_deleted`; on a Warpgate shared with
    other Cove instances, a ticket of theirs on another instance's target is left and counted in
    `tickets_left_on_other_instances`, not a failed item), and every live Warpgate session of theirs is
    closed, on every target: the shell, the web UI and each VM (`sessions_closed`), since a key or a
    ticket signs in without the identity provider and an open session never asks it again. A session
    open until the close could add a key or mint a ticket, so keys, tickets and sessions are handled
    again until a pass finds nothing new, three passes at most; every pass's items are reported, and a
    list still finding new ones in the third pass gets a failed `*` entry. Last their Warpgate user is
    deleted (`warpgate_user`), which takes their Warpgate roles, user API tokens, passwords, one-time
    codes and certificates with it, each of which signs in without the identity provider; Warpgate
    having no such user is reported as `not_found`, not a failure. Warpgate deletes every ticket in a
    user's name with the user, so their tickets are listed again first: while any is on a target another
    Cove instance owns, or gives no target id, or the listing fails, the user is kept and is a failed
    item saying why (that instance's offboarding removes its own tickets; then run the call again). A
    kept user keeps its password, user API tokens, one-time codes and certificates, since another
    instance still uses it, but the person is taken out of every Warpgate role bound to a target this
    instance owns (only the membership: the role and its target bindings are not changed), and their
    sessions are closed once more; the `warpgate_user` error names each role taken away, and those that
    also covered another instance's targets, so that instance's operator can grant them again. A
    Warpgate admin role is never taken away: a kept user who holds one, or whose admin roles could not
    be listed, gets `warpgate_admin_roles_error`, a failed item naming it, since with it they can still
    give themselves access to this instance's targets and a Warpgate admin must remove it. A user that
    could not be deleted is a failed item too; so is, deleting nothing, the user that owns Cove's own
    Warpgate token, or a name several users share regardless of case. A Warpgate user whose name differs
    only in letter case from the offboarded name and is another live Cove user's is left alone, with its
    keys, tickets and sessions, and `warpgate_user` is a failed item naming it; so it is when that could
    not be checked. The credential step then runs once more, so a key, webhook or share such a session
    created in between is ended and reported too; if that sweep fails, `second_sweep_error` says why, a
    failed item. Then they are removed from every team they belong to, every secret in their own (user)
    scope is deleted (team, project and VM secrets stay with the team, project or VM), and every VM they
    own is stopped, under its lifecycle lock and as read again under it: one in the middle of a
    transition then is not touched and is a failed item. VMs are never deleted or reassigned. On a host
    with the secrets feature off, the user's stored secrets are still removed from the store (a dry run
    lists them) and `secrets_kept` says the feature is off; with none stored the list is empty, which is
    not a failed item. A failure of one of these items is reported in its entry and does not stop the
    others, so the response is 200 even when some items failed; run the call again to retry them. A
    failed item is an entry with `ok` false, a VM whose `outcome` is `failed`, a `warpgate_role` or
    `warpgate_user` whose `outcome` is `failed`, any `cli_sessions_failed` entry, a
    `second_sweep_error`, or a `warpgate_admin_roles_error`.

    With `{"dry_run": true}` the response is the same report and nothing is changed: no record, no write
    to Warpgate (it only names the Warpgate role and user it would delete, lists their keys, tickets and
    sessions, and for a kept user names the roles it would take them out of and their admin roles), no
    VM stopped. A real run is an empty body or `{"dry_run": false}` sent as `application/json`; anything
    else (no `dry_run`, a non-boolean one, another field, a non-object, a body without a JSON content
    type) is 400 `validation_failed` and nothing runs. Every call, the dry run included, writes one
    `user.offboarded` audit row: the administrator, the sudo context, the size of each list, the
    Warpgate ids ended and the number of failed items.

    The credential transaction also shuts the person out of Cove (`disabled` in the report; a dry run
    says it would): from its commit on, every request they make, through any listener, is refused with
    403 `user_disabled`, and nothing that would hand them a credential or a way in (an API key, a
    webhook, a share, a team membership, a service key bound to them, a CLI or connect ticket, an SSH
    key, a connected app, a VM) is created, whoever asks; a request already in flight is refused once it
    reaches its own write. Signing in through the identity provider again gives them a new Warpgate
    user, which Cove refuses the same way, and Cove sets up no Warpgate role for them while they own
    VMs. `POST /api/admin/users/{username}/enable` lets them back in. Remove them from the identity
    provider too, as defence in depth. Offboarding yourself is refused (422 `validation_failed`): it
    would shut you out; so is offboarding the last administrator who is not disabled. `POST
    /api/admin/users/{username}/revoke-sessions` is the credential-only subset.

    Sudo-gated: it runs only from a session with a fresh login (SSH, the web UI or the Unix socket).
    Every API key, an admin key included, gets 401 `sudo_required`.

    Args:
        username (str):
        body (OffboardUserRequest | Unset): `POST /api/admin/users/{username}/offboard` request
            body. An absent body
            means `{"dry_run": false}`; a body must carry `dry_run`. An unknown field
            is refused, so a misspelt `dry_run` can never run the real offboarding.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | SudoRequiredBody | CliTooOldBody | OffboardUserReport
    """

    return sync_detailed(
        username=username,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient | Client,
    body: OffboardUserRequest | Unset = UNSET,
) -> Response[ApiError | SudoRequiredBody | CliTooOldBody | OffboardUserReport]:
    """Offboard one person

     Ends everything one person holds in Cove and reports each item. First, in one transaction: every CLI
    session, connected app and service key bound to them, every direct share to them on any VM (their
    Warpgate access to it is then dropped, retried until Warpgate confirms it), every personal and admin
    API key they own, and every webhook subscription they own, of any scope, which is disabled with
    reason `owner-offboarded` (its deliveries not yet sent are dropped, and it cannot be re-enabled,
    changed or replayed). A CLI session Warpgate cannot delete still works: it is listed in
    `cli_sessions_failed`, a failed item. If any of the Cove-side changes fails, none of it lands and
    the call fails. Only an administrator can offboard, and only a person: a `svc:` or `team:` name is
    404. Then, one item at a time: first Cove's own Warpgate role for them (the one Cove binds to their
    VMs' targets) is deleted (`warpgate_role`), which unbinds those targets; the targets stay, and no
    other role is touched, even one whose only member is them. No such role is `not_found`, and a role
    that could not be found or deleted is a failed item. Then, belt and braces, every SSH public key of
    theirs at Warpgate is deleted (`ssh_keys_deleted`), every Warpgate ticket in their name on a target
    this Cove instance owns, whatever minted it, and every port invite they minted on any VM this
    instance owns, including one on a VM someone else owns (a ticket in the owner's name, found by the
    `vm.invite.created` audit row naming them), is deleted (`tickets_deleted`; on a Warpgate shared with
    other Cove instances, a ticket of theirs on another instance's target is left and counted in
    `tickets_left_on_other_instances`, not a failed item), and every live Warpgate session of theirs is
    closed, on every target: the shell, the web UI and each VM (`sessions_closed`), since a key or a
    ticket signs in without the identity provider and an open session never asks it again. A session
    open until the close could add a key or mint a ticket, so keys, tickets and sessions are handled
    again until a pass finds nothing new, three passes at most; every pass's items are reported, and a
    list still finding new ones in the third pass gets a failed `*` entry. Last their Warpgate user is
    deleted (`warpgate_user`), which takes their Warpgate roles, user API tokens, passwords, one-time
    codes and certificates with it, each of which signs in without the identity provider; Warpgate
    having no such user is reported as `not_found`, not a failure. Warpgate deletes every ticket in a
    user's name with the user, so their tickets are listed again first: while any is on a target another
    Cove instance owns, or gives no target id, or the listing fails, the user is kept and is a failed
    item saying why (that instance's offboarding removes its own tickets; then run the call again). A
    kept user keeps its password, user API tokens, one-time codes and certificates, since another
    instance still uses it, but the person is taken out of every Warpgate role bound to a target this
    instance owns (only the membership: the role and its target bindings are not changed), and their
    sessions are closed once more; the `warpgate_user` error names each role taken away, and those that
    also covered another instance's targets, so that instance's operator can grant them again. A
    Warpgate admin role is never taken away: a kept user who holds one, or whose admin roles could not
    be listed, gets `warpgate_admin_roles_error`, a failed item naming it, since with it they can still
    give themselves access to this instance's targets and a Warpgate admin must remove it. A user that
    could not be deleted is a failed item too; so is, deleting nothing, the user that owns Cove's own
    Warpgate token, or a name several users share regardless of case. A Warpgate user whose name differs
    only in letter case from the offboarded name and is another live Cove user's is left alone, with its
    keys, tickets and sessions, and `warpgate_user` is a failed item naming it; so it is when that could
    not be checked. The credential step then runs once more, so a key, webhook or share such a session
    created in between is ended and reported too; if that sweep fails, `second_sweep_error` says why, a
    failed item. Then they are removed from every team they belong to, every secret in their own (user)
    scope is deleted (team, project and VM secrets stay with the team, project or VM), and every VM they
    own is stopped, under its lifecycle lock and as read again under it: one in the middle of a
    transition then is not touched and is a failed item. VMs are never deleted or reassigned. On a host
    with the secrets feature off, the user's stored secrets are still removed from the store (a dry run
    lists them) and `secrets_kept` says the feature is off; with none stored the list is empty, which is
    not a failed item. A failure of one of these items is reported in its entry and does not stop the
    others, so the response is 200 even when some items failed; run the call again to retry them. A
    failed item is an entry with `ok` false, a VM whose `outcome` is `failed`, a `warpgate_role` or
    `warpgate_user` whose `outcome` is `failed`, any `cli_sessions_failed` entry, a
    `second_sweep_error`, or a `warpgate_admin_roles_error`.

    With `{"dry_run": true}` the response is the same report and nothing is changed: no record, no write
    to Warpgate (it only names the Warpgate role and user it would delete, lists their keys, tickets and
    sessions, and for a kept user names the roles it would take them out of and their admin roles), no
    VM stopped. A real run is an empty body or `{"dry_run": false}` sent as `application/json`; anything
    else (no `dry_run`, a non-boolean one, another field, a non-object, a body without a JSON content
    type) is 400 `validation_failed` and nothing runs. Every call, the dry run included, writes one
    `user.offboarded` audit row: the administrator, the sudo context, the size of each list, the
    Warpgate ids ended and the number of failed items.

    The credential transaction also shuts the person out of Cove (`disabled` in the report; a dry run
    says it would): from its commit on, every request they make, through any listener, is refused with
    403 `user_disabled`, and nothing that would hand them a credential or a way in (an API key, a
    webhook, a share, a team membership, a service key bound to them, a CLI or connect ticket, an SSH
    key, a connected app, a VM) is created, whoever asks; a request already in flight is refused once it
    reaches its own write. Signing in through the identity provider again gives them a new Warpgate
    user, which Cove refuses the same way, and Cove sets up no Warpgate role for them while they own
    VMs. `POST /api/admin/users/{username}/enable` lets them back in. Remove them from the identity
    provider too, as defence in depth. Offboarding yourself is refused (422 `validation_failed`): it
    would shut you out; so is offboarding the last administrator who is not disabled. `POST
    /api/admin/users/{username}/revoke-sessions` is the credential-only subset.

    Sudo-gated: it runs only from a session with a fresh login (SSH, the web UI or the Unix socket).
    Every API key, an admin key included, gets 401 `sudo_required`.

    Args:
        username (str):
        body (OffboardUserRequest | Unset): `POST /api/admin/users/{username}/offboard` request
            body. An absent body
            means `{"dry_run": false}`; a body must carry `dry_run`. An unknown field
            is refused, so a misspelt `dry_run` can never run the real offboarding.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | SudoRequiredBody | CliTooOldBody | OffboardUserReport]
    """

    kwargs = _get_kwargs(
        username=username,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient | Client,
    body: OffboardUserRequest | Unset = UNSET,
) -> ApiError | SudoRequiredBody | CliTooOldBody | OffboardUserReport | None:
    """Offboard one person

     Ends everything one person holds in Cove and reports each item. First, in one transaction: every CLI
    session, connected app and service key bound to them, every direct share to them on any VM (their
    Warpgate access to it is then dropped, retried until Warpgate confirms it), every personal and admin
    API key they own, and every webhook subscription they own, of any scope, which is disabled with
    reason `owner-offboarded` (its deliveries not yet sent are dropped, and it cannot be re-enabled,
    changed or replayed). A CLI session Warpgate cannot delete still works: it is listed in
    `cli_sessions_failed`, a failed item. If any of the Cove-side changes fails, none of it lands and
    the call fails. Only an administrator can offboard, and only a person: a `svc:` or `team:` name is
    404. Then, one item at a time: first Cove's own Warpgate role for them (the one Cove binds to their
    VMs' targets) is deleted (`warpgate_role`), which unbinds those targets; the targets stay, and no
    other role is touched, even one whose only member is them. No such role is `not_found`, and a role
    that could not be found or deleted is a failed item. Then, belt and braces, every SSH public key of
    theirs at Warpgate is deleted (`ssh_keys_deleted`), every Warpgate ticket in their name on a target
    this Cove instance owns, whatever minted it, and every port invite they minted on any VM this
    instance owns, including one on a VM someone else owns (a ticket in the owner's name, found by the
    `vm.invite.created` audit row naming them), is deleted (`tickets_deleted`; on a Warpgate shared with
    other Cove instances, a ticket of theirs on another instance's target is left and counted in
    `tickets_left_on_other_instances`, not a failed item), and every live Warpgate session of theirs is
    closed, on every target: the shell, the web UI and each VM (`sessions_closed`), since a key or a
    ticket signs in without the identity provider and an open session never asks it again. A session
    open until the close could add a key or mint a ticket, so keys, tickets and sessions are handled
    again until a pass finds nothing new, three passes at most; every pass's items are reported, and a
    list still finding new ones in the third pass gets a failed `*` entry. Last their Warpgate user is
    deleted (`warpgate_user`), which takes their Warpgate roles, user API tokens, passwords, one-time
    codes and certificates with it, each of which signs in without the identity provider; Warpgate
    having no such user is reported as `not_found`, not a failure. Warpgate deletes every ticket in a
    user's name with the user, so their tickets are listed again first: while any is on a target another
    Cove instance owns, or gives no target id, or the listing fails, the user is kept and is a failed
    item saying why (that instance's offboarding removes its own tickets; then run the call again). A
    kept user keeps its password, user API tokens, one-time codes and certificates, since another
    instance still uses it, but the person is taken out of every Warpgate role bound to a target this
    instance owns (only the membership: the role and its target bindings are not changed), and their
    sessions are closed once more; the `warpgate_user` error names each role taken away, and those that
    also covered another instance's targets, so that instance's operator can grant them again. A
    Warpgate admin role is never taken away: a kept user who holds one, or whose admin roles could not
    be listed, gets `warpgate_admin_roles_error`, a failed item naming it, since with it they can still
    give themselves access to this instance's targets and a Warpgate admin must remove it. A user that
    could not be deleted is a failed item too; so is, deleting nothing, the user that owns Cove's own
    Warpgate token, or a name several users share regardless of case. A Warpgate user whose name differs
    only in letter case from the offboarded name and is another live Cove user's is left alone, with its
    keys, tickets and sessions, and `warpgate_user` is a failed item naming it; so it is when that could
    not be checked. The credential step then runs once more, so a key, webhook or share such a session
    created in between is ended and reported too; if that sweep fails, `second_sweep_error` says why, a
    failed item. Then they are removed from every team they belong to, every secret in their own (user)
    scope is deleted (team, project and VM secrets stay with the team, project or VM), and every VM they
    own is stopped, under its lifecycle lock and as read again under it: one in the middle of a
    transition then is not touched and is a failed item. VMs are never deleted or reassigned. On a host
    with the secrets feature off, the user's stored secrets are still removed from the store (a dry run
    lists them) and `secrets_kept` says the feature is off; with none stored the list is empty, which is
    not a failed item. A failure of one of these items is reported in its entry and does not stop the
    others, so the response is 200 even when some items failed; run the call again to retry them. A
    failed item is an entry with `ok` false, a VM whose `outcome` is `failed`, a `warpgate_role` or
    `warpgate_user` whose `outcome` is `failed`, any `cli_sessions_failed` entry, a
    `second_sweep_error`, or a `warpgate_admin_roles_error`.

    With `{"dry_run": true}` the response is the same report and nothing is changed: no record, no write
    to Warpgate (it only names the Warpgate role and user it would delete, lists their keys, tickets and
    sessions, and for a kept user names the roles it would take them out of and their admin roles), no
    VM stopped. A real run is an empty body or `{"dry_run": false}` sent as `application/json`; anything
    else (no `dry_run`, a non-boolean one, another field, a non-object, a body without a JSON content
    type) is 400 `validation_failed` and nothing runs. Every call, the dry run included, writes one
    `user.offboarded` audit row: the administrator, the sudo context, the size of each list, the
    Warpgate ids ended and the number of failed items.

    The credential transaction also shuts the person out of Cove (`disabled` in the report; a dry run
    says it would): from its commit on, every request they make, through any listener, is refused with
    403 `user_disabled`, and nothing that would hand them a credential or a way in (an API key, a
    webhook, a share, a team membership, a service key bound to them, a CLI or connect ticket, an SSH
    key, a connected app, a VM) is created, whoever asks; a request already in flight is refused once it
    reaches its own write. Signing in through the identity provider again gives them a new Warpgate
    user, which Cove refuses the same way, and Cove sets up no Warpgate role for them while they own
    VMs. `POST /api/admin/users/{username}/enable` lets them back in. Remove them from the identity
    provider too, as defence in depth. Offboarding yourself is refused (422 `validation_failed`): it
    would shut you out; so is offboarding the last administrator who is not disabled. `POST
    /api/admin/users/{username}/revoke-sessions` is the credential-only subset.

    Sudo-gated: it runs only from a session with a fresh login (SSH, the web UI or the Unix socket).
    Every API key, an admin key included, gets 401 `sudo_required`.

    Args:
        username (str):
        body (OffboardUserRequest | Unset): `POST /api/admin/users/{username}/offboard` request
            body. An absent body
            means `{"dry_run": false}`; a body must carry `dry_run`. An unknown field
            is refused, so a misspelt `dry_run` can never run the real offboarding.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | SudoRequiredBody | CliTooOldBody | OffboardUserReport
    """

    return (
        await asyncio_detailed(
            username=username,
            client=client,
            body=body,
        )
    ).parsed
