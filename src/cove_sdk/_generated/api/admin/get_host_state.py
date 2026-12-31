from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.admin_host_state_response import AdminHostStateResponse
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/admin/host-state",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AdminHostStateResponse | ApiError | CliTooOldBody | None:
    if response.status_code == 200:
        response_200 = AdminHostStateResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiError.from_dict(response.json())

        return response_403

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
) -> Response[AdminHostStateResponse | ApiError | CliTooOldBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AdminHostStateResponse | ApiError | CliTooOldBody]:
    """Read the host's administrative gauges

     Four host-wide counters for an administrator's dashboard, all read live and all informational — a
    failure computing any one of them yields a zero or an empty list rather than an error, because a
    broken gauge must not break the page.

    - `ttl_pending_count` — VMs whose expiry has come due and are waiting for the next sweep to remove
    them. Counts a VM once even when both expiry rules (delete-after-stop grace elapsed, maximum-
    lifetime cap exceeded) apply.
    - `audit_emit_failed_total` — audit-log rows this daemon process failed to write. Non-zero means the
    audit trail has gaps; a sustained rise means the audit log is effectively down.
    - `snapshot_images` — per-image disk usage of the retained start-up checkpoints Cove keeps so that
    creating a VM is fast: how many versions are retained per image and their summed apparent size.
    Sizes overstate what deleting them would actually reclaim, because copy-on-write extents are shared.
    - `snapshot_last_reap` — the most recent cleanup pass that actually freed space, or absent if none
    has this process.
    - `broadcast_lag` — per (channel, consumer) counts of events dropped because that consumer fell
    behind. Names which consumer is lagging and by how much.
    - `embedded_agent_version` — the version of the guest agent this build embeds, or `null` when it
    embeds none. It stays set when the daemon could not extract the agent at startup. A VM whose agent
    reports another version is not running the host's agent.
    - `agent_hot_patch` — whether this daemon can hot-patch guests with the embedded agent: `false` when
    the build embeds none or the daemon could not extract it at startup (`POST /api/admin/update-agents`
    can still push an uploaded binary).
    - `key_presentations_ignored_total` — tokens presented to `POST /api/api-keys/revoke` this process
    that revoked nothing: not a key, no matching key, or a key already revoked. Those presentations
    write no audit row (only a revocation does), so this is where they show. A sudden climb means
    someone is sending junk to the anonymous route.
    - `request_refusals` — requests the external listener refused, per route group (`mcp`,
    `oauth_token`, `oauth`, `api`) and reason: `address_denied` (403, the group's address lists),
    `rate_limited_address` or `rate_limited_credential` (429, a spent budget). The numbers to tune
    `[api.limits]` by.
    - `connection_table_notices` — sentences about this host's table of connections that an
    administrator should read: the last sweep of the VMs' closed ones failed, or the table is too small
    for the VMs that are up. Empty while all is well, and on a Mac.
    - `peer_guard` — on a host linked to another, the state of the nftables table that keeps VMs off the
    link: `in_force`, `not_fully_read` (nftables took it, but its listing could not be read, or not in
    full) or `not_in_force`, with the `host`, `since` when, and the reason in `detail`.
    `sign_in_address` is `not_checked` while a peer's `source` or `[network] fleet_vm_block` is not set.
    `null` on any other host.
    - `vm_addresses` — on a server with worker hosts, checked for this answer: `unconfirmed` names each
    worker VM whose address this server cannot confirm, with its `host` and, in `other_vm_id`, the VM at
    the same address (`other_vm_name` is its name when this server has it on record; `other_vm_id` is
    `null` when the host reports another address than the one on record). The SSH host key of such a VM
    is not stored after a start, and one at the address of another VM also gets no new Warpgate target.
    `hosts_not_checked` names the hosts that did not answer in time. `null` without a worker host, and
    for a key without `admin:vms:read`, because the field names VMs.
    - `fleet_vm_ranges` — with `[network] fleet_vm_block` set, one entry for each host whose VM range is
    missing in the setting of a host, that has no such setting itself, or that has not said its range:
    the `host`, the `level` (`error` for one of the first two that has VMs, which are then not kept
    apart from the VMs of another host, else `warning`) and in `detail` the line to add and where.
    - `disk_numbers_kept` — the ids of the VMs whose old disk keeps its device number, because cove
    could not finish giving it back; it tries again by itself, and the log of the VM's `cove-blk-free@`
    service says why. `null` for a key without `admin:vms:read`, and while `disk_numbers_unread` says
    why it cannot be told.

    Counters that say `this process` reset when the daemon restarts.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdminHostStateResponse | ApiError | CliTooOldBody]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> AdminHostStateResponse | ApiError | CliTooOldBody | None:
    """Read the host's administrative gauges

     Four host-wide counters for an administrator's dashboard, all read live and all informational — a
    failure computing any one of them yields a zero or an empty list rather than an error, because a
    broken gauge must not break the page.

    - `ttl_pending_count` — VMs whose expiry has come due and are waiting for the next sweep to remove
    them. Counts a VM once even when both expiry rules (delete-after-stop grace elapsed, maximum-
    lifetime cap exceeded) apply.
    - `audit_emit_failed_total` — audit-log rows this daemon process failed to write. Non-zero means the
    audit trail has gaps; a sustained rise means the audit log is effectively down.
    - `snapshot_images` — per-image disk usage of the retained start-up checkpoints Cove keeps so that
    creating a VM is fast: how many versions are retained per image and their summed apparent size.
    Sizes overstate what deleting them would actually reclaim, because copy-on-write extents are shared.
    - `snapshot_last_reap` — the most recent cleanup pass that actually freed space, or absent if none
    has this process.
    - `broadcast_lag` — per (channel, consumer) counts of events dropped because that consumer fell
    behind. Names which consumer is lagging and by how much.
    - `embedded_agent_version` — the version of the guest agent this build embeds, or `null` when it
    embeds none. It stays set when the daemon could not extract the agent at startup. A VM whose agent
    reports another version is not running the host's agent.
    - `agent_hot_patch` — whether this daemon can hot-patch guests with the embedded agent: `false` when
    the build embeds none or the daemon could not extract it at startup (`POST /api/admin/update-agents`
    can still push an uploaded binary).
    - `key_presentations_ignored_total` — tokens presented to `POST /api/api-keys/revoke` this process
    that revoked nothing: not a key, no matching key, or a key already revoked. Those presentations
    write no audit row (only a revocation does), so this is where they show. A sudden climb means
    someone is sending junk to the anonymous route.
    - `request_refusals` — requests the external listener refused, per route group (`mcp`,
    `oauth_token`, `oauth`, `api`) and reason: `address_denied` (403, the group's address lists),
    `rate_limited_address` or `rate_limited_credential` (429, a spent budget). The numbers to tune
    `[api.limits]` by.
    - `connection_table_notices` — sentences about this host's table of connections that an
    administrator should read: the last sweep of the VMs' closed ones failed, or the table is too small
    for the VMs that are up. Empty while all is well, and on a Mac.
    - `peer_guard` — on a host linked to another, the state of the nftables table that keeps VMs off the
    link: `in_force`, `not_fully_read` (nftables took it, but its listing could not be read, or not in
    full) or `not_in_force`, with the `host`, `since` when, and the reason in `detail`.
    `sign_in_address` is `not_checked` while a peer's `source` or `[network] fleet_vm_block` is not set.
    `null` on any other host.
    - `vm_addresses` — on a server with worker hosts, checked for this answer: `unconfirmed` names each
    worker VM whose address this server cannot confirm, with its `host` and, in `other_vm_id`, the VM at
    the same address (`other_vm_name` is its name when this server has it on record; `other_vm_id` is
    `null` when the host reports another address than the one on record). The SSH host key of such a VM
    is not stored after a start, and one at the address of another VM also gets no new Warpgate target.
    `hosts_not_checked` names the hosts that did not answer in time. `null` without a worker host, and
    for a key without `admin:vms:read`, because the field names VMs.
    - `fleet_vm_ranges` — with `[network] fleet_vm_block` set, one entry for each host whose VM range is
    missing in the setting of a host, that has no such setting itself, or that has not said its range:
    the `host`, the `level` (`error` for one of the first two that has VMs, which are then not kept
    apart from the VMs of another host, else `warning`) and in `detail` the line to add and where.
    - `disk_numbers_kept` — the ids of the VMs whose old disk keeps its device number, because cove
    could not finish giving it back; it tries again by itself, and the log of the VM's `cove-blk-free@`
    service says why. `null` for a key without `admin:vms:read`, and while `disk_numbers_unread` says
    why it cannot be told.

    Counters that say `this process` reset when the daemon restarts.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdminHostStateResponse | ApiError | CliTooOldBody
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AdminHostStateResponse | ApiError | CliTooOldBody]:
    """Read the host's administrative gauges

     Four host-wide counters for an administrator's dashboard, all read live and all informational — a
    failure computing any one of them yields a zero or an empty list rather than an error, because a
    broken gauge must not break the page.

    - `ttl_pending_count` — VMs whose expiry has come due and are waiting for the next sweep to remove
    them. Counts a VM once even when both expiry rules (delete-after-stop grace elapsed, maximum-
    lifetime cap exceeded) apply.
    - `audit_emit_failed_total` — audit-log rows this daemon process failed to write. Non-zero means the
    audit trail has gaps; a sustained rise means the audit log is effectively down.
    - `snapshot_images` — per-image disk usage of the retained start-up checkpoints Cove keeps so that
    creating a VM is fast: how many versions are retained per image and their summed apparent size.
    Sizes overstate what deleting them would actually reclaim, because copy-on-write extents are shared.
    - `snapshot_last_reap` — the most recent cleanup pass that actually freed space, or absent if none
    has this process.
    - `broadcast_lag` — per (channel, consumer) counts of events dropped because that consumer fell
    behind. Names which consumer is lagging and by how much.
    - `embedded_agent_version` — the version of the guest agent this build embeds, or `null` when it
    embeds none. It stays set when the daemon could not extract the agent at startup. A VM whose agent
    reports another version is not running the host's agent.
    - `agent_hot_patch` — whether this daemon can hot-patch guests with the embedded agent: `false` when
    the build embeds none or the daemon could not extract it at startup (`POST /api/admin/update-agents`
    can still push an uploaded binary).
    - `key_presentations_ignored_total` — tokens presented to `POST /api/api-keys/revoke` this process
    that revoked nothing: not a key, no matching key, or a key already revoked. Those presentations
    write no audit row (only a revocation does), so this is where they show. A sudden climb means
    someone is sending junk to the anonymous route.
    - `request_refusals` — requests the external listener refused, per route group (`mcp`,
    `oauth_token`, `oauth`, `api`) and reason: `address_denied` (403, the group's address lists),
    `rate_limited_address` or `rate_limited_credential` (429, a spent budget). The numbers to tune
    `[api.limits]` by.
    - `connection_table_notices` — sentences about this host's table of connections that an
    administrator should read: the last sweep of the VMs' closed ones failed, or the table is too small
    for the VMs that are up. Empty while all is well, and on a Mac.
    - `peer_guard` — on a host linked to another, the state of the nftables table that keeps VMs off the
    link: `in_force`, `not_fully_read` (nftables took it, but its listing could not be read, or not in
    full) or `not_in_force`, with the `host`, `since` when, and the reason in `detail`.
    `sign_in_address` is `not_checked` while a peer's `source` or `[network] fleet_vm_block` is not set.
    `null` on any other host.
    - `vm_addresses` — on a server with worker hosts, checked for this answer: `unconfirmed` names each
    worker VM whose address this server cannot confirm, with its `host` and, in `other_vm_id`, the VM at
    the same address (`other_vm_name` is its name when this server has it on record; `other_vm_id` is
    `null` when the host reports another address than the one on record). The SSH host key of such a VM
    is not stored after a start, and one at the address of another VM also gets no new Warpgate target.
    `hosts_not_checked` names the hosts that did not answer in time. `null` without a worker host, and
    for a key without `admin:vms:read`, because the field names VMs.
    - `fleet_vm_ranges` — with `[network] fleet_vm_block` set, one entry for each host whose VM range is
    missing in the setting of a host, that has no such setting itself, or that has not said its range:
    the `host`, the `level` (`error` for one of the first two that has VMs, which are then not kept
    apart from the VMs of another host, else `warning`) and in `detail` the line to add and where.
    - `disk_numbers_kept` — the ids of the VMs whose old disk keeps its device number, because cove
    could not finish giving it back; it tries again by itself, and the log of the VM's `cove-blk-free@`
    service says why. `null` for a key without `admin:vms:read`, and while `disk_numbers_unread` says
    why it cannot be told.

    Counters that say `this process` reset when the daemon restarts.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdminHostStateResponse | ApiError | CliTooOldBody]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> AdminHostStateResponse | ApiError | CliTooOldBody | None:
    """Read the host's administrative gauges

     Four host-wide counters for an administrator's dashboard, all read live and all informational — a
    failure computing any one of them yields a zero or an empty list rather than an error, because a
    broken gauge must not break the page.

    - `ttl_pending_count` — VMs whose expiry has come due and are waiting for the next sweep to remove
    them. Counts a VM once even when both expiry rules (delete-after-stop grace elapsed, maximum-
    lifetime cap exceeded) apply.
    - `audit_emit_failed_total` — audit-log rows this daemon process failed to write. Non-zero means the
    audit trail has gaps; a sustained rise means the audit log is effectively down.
    - `snapshot_images` — per-image disk usage of the retained start-up checkpoints Cove keeps so that
    creating a VM is fast: how many versions are retained per image and their summed apparent size.
    Sizes overstate what deleting them would actually reclaim, because copy-on-write extents are shared.
    - `snapshot_last_reap` — the most recent cleanup pass that actually freed space, or absent if none
    has this process.
    - `broadcast_lag` — per (channel, consumer) counts of events dropped because that consumer fell
    behind. Names which consumer is lagging and by how much.
    - `embedded_agent_version` — the version of the guest agent this build embeds, or `null` when it
    embeds none. It stays set when the daemon could not extract the agent at startup. A VM whose agent
    reports another version is not running the host's agent.
    - `agent_hot_patch` — whether this daemon can hot-patch guests with the embedded agent: `false` when
    the build embeds none or the daemon could not extract it at startup (`POST /api/admin/update-agents`
    can still push an uploaded binary).
    - `key_presentations_ignored_total` — tokens presented to `POST /api/api-keys/revoke` this process
    that revoked nothing: not a key, no matching key, or a key already revoked. Those presentations
    write no audit row (only a revocation does), so this is where they show. A sudden climb means
    someone is sending junk to the anonymous route.
    - `request_refusals` — requests the external listener refused, per route group (`mcp`,
    `oauth_token`, `oauth`, `api`) and reason: `address_denied` (403, the group's address lists),
    `rate_limited_address` or `rate_limited_credential` (429, a spent budget). The numbers to tune
    `[api.limits]` by.
    - `connection_table_notices` — sentences about this host's table of connections that an
    administrator should read: the last sweep of the VMs' closed ones failed, or the table is too small
    for the VMs that are up. Empty while all is well, and on a Mac.
    - `peer_guard` — on a host linked to another, the state of the nftables table that keeps VMs off the
    link: `in_force`, `not_fully_read` (nftables took it, but its listing could not be read, or not in
    full) or `not_in_force`, with the `host`, `since` when, and the reason in `detail`.
    `sign_in_address` is `not_checked` while a peer's `source` or `[network] fleet_vm_block` is not set.
    `null` on any other host.
    - `vm_addresses` — on a server with worker hosts, checked for this answer: `unconfirmed` names each
    worker VM whose address this server cannot confirm, with its `host` and, in `other_vm_id`, the VM at
    the same address (`other_vm_name` is its name when this server has it on record; `other_vm_id` is
    `null` when the host reports another address than the one on record). The SSH host key of such a VM
    is not stored after a start, and one at the address of another VM also gets no new Warpgate target.
    `hosts_not_checked` names the hosts that did not answer in time. `null` without a worker host, and
    for a key without `admin:vms:read`, because the field names VMs.
    - `fleet_vm_ranges` — with `[network] fleet_vm_block` set, one entry for each host whose VM range is
    missing in the setting of a host, that has no such setting itself, or that has not said its range:
    the `host`, the `level` (`error` for one of the first two that has VMs, which are then not kept
    apart from the VMs of another host, else `warning`) and in `detail` the line to add and where.
    - `disk_numbers_kept` — the ids of the VMs whose old disk keeps its device number, because cove
    could not finish giving it back; it tries again by itself, and the log of the VM's `cove-blk-free@`
    service says why. `null` for a key without `admin:vms:read`, and while `disk_numbers_unread` says
    why it cannot be told.

    Counters that say `this process` reset when the daemon restarts.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdminHostStateResponse | ApiError | CliTooOldBody
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
