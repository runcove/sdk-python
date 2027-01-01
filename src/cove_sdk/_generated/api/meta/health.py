from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cli_too_old_body import CliTooOldBody
from ...models.health_response import HealthResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/health",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CliTooOldBody | HealthResponse | None:
    if response.status_code == 200:
        response_200 = HealthResponse.from_dict(response.json())

        return response_200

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
) -> Response[ApiError | CliTooOldBody | HealthResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ApiError | CliTooOldBody | HealthResponse]:
    """Health probe (anonymous)

     Anonymous liveness probe: current VM counts, pool availability, uptime, and build/version metadata.
    Load balancers and `cove version`'s server probe use this to confirm the daemon is up and to read
    `min_cli_version` / `api_version` for compatibility.

    `traffic_monitor` says whether auto-pause is configured and whether the traffic monitor it depends
    on is running. The daemon starts even when that monitor fails to load, so deploy checks fail on
    `auto_pause_enabled: true` with any `state` other than `loaded`. Servers that predate the field omit
    it.

    `wake_jump` is `true` while this server's wake jump is active: a plain `ssh` through Warpgate to a
    hibernated VM then waits while the VM wakes. It is absent when the jump is off or not registered,
    and from servers that predate it.

    `oci_refused` is set while this daemon refuses every OCI image reference because it could not build
    its registry client, and says why. `status` stays `ok`: its VMs and golden images still work, so
    deploy checks that care about OCI images should fail on the field. It is absent when the client is
    built, and from servers that predate it.

    `connection_limit_off` is set, saying so, while this daemon's limit of open connections per VM
    (`[network] max_connections_per_vm`) is not in force, because it could not write its table; the
    daemon's log says why, and it tries again every minute. VMs run all the same and `status` stays
    `ok`. It is absent while the limit is in force, on a host without one (macOS), and from servers that
    predate it.

    `disk_numbers_kept` is set while the old disks of so many VMs keep their device number, because cove
    could not finish giving them back. It tries again by itself, `status` stays `ok`, and no other VM is
    held up. The administrators' host state names the VMs. It is absent when there is none, when that
    cannot be told (the host state says so), and from servers that predate it.

    `unknown_port_drop` says whether frames from ports on this daemon's bridge that are neither
    registered nor in `[network] trusted_ports` are dropped: its `state` is `on`, `off` (`ports` names
    the ports that keep it off, `reason` says why) or `not_applicable`. `status` stays `ok`. It is
    absent from servers that predate it.

    `egress_unenforced` is set while this daemon's egress table cannot enforce restricted network
    policies because a bridge netfilter switch (`net.bridge.bridge-nf-call-iptables` or `-ip6tables`) is
    not 1, as the egress repair pass last read it, and names the switch. New restricted policies are
    refused while it is set, and VMs already restricted are not enforced, so deploy checks should fail
    on the field. `status` stays `ok`. It is absent while every switch is on, on a host that does not
    enforce with nftables, and from servers that predate it. It is also set, with the reason, on a host
    whose config asks for enforcement and that cannot give it.

    `egress_enforcing` is `true` while this server's config asks for egress enforcement
    (`[network.egress] enforce`), which is in progress and for a test host only. It is absent otherwise,
    and from servers that predate it.

    `own_memory_swap` is set while cove's own memory can be swapped out, some of it is in swap already,
    or cove cannot tell. It says which, and the step that fixes it, and is up to ten seconds old. A VM
    that runs in cove's own group is named there too: cove's memory is still kept out of swap then, but
    that VM gives back less memory when it is paused. `status` stays `ok`. It is absent while nothing is
    wrong, on a Mac, and from servers that predate it.

    `instance` is the `[daemon] instance_label`, set only on a test instance. It is absent on every
    other server, and from servers that predate it, so test tooling that must not run destructive or
    upgrade checks elsewhere can refuse unless it reads the label it expects.

    Root `GET /health` (no `/api` prefix) answers the identical handler on every listener, for
    infrastructure that cannot be pointed at a prefixed path — it carries no public description (see the
    exclusion list in `crate::openapi`). This `/api/health` operation is the described one, and it is
    reachable only on the external bearer-key listener: the Unix-socket and Warpgate-fronted listeners
    serve this same handler only at the unprefixed root path.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | HealthResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ApiError | CliTooOldBody | HealthResponse | None:
    """Health probe (anonymous)

     Anonymous liveness probe: current VM counts, pool availability, uptime, and build/version metadata.
    Load balancers and `cove version`'s server probe use this to confirm the daemon is up and to read
    `min_cli_version` / `api_version` for compatibility.

    `traffic_monitor` says whether auto-pause is configured and whether the traffic monitor it depends
    on is running. The daemon starts even when that monitor fails to load, so deploy checks fail on
    `auto_pause_enabled: true` with any `state` other than `loaded`. Servers that predate the field omit
    it.

    `wake_jump` is `true` while this server's wake jump is active: a plain `ssh` through Warpgate to a
    hibernated VM then waits while the VM wakes. It is absent when the jump is off or not registered,
    and from servers that predate it.

    `oci_refused` is set while this daemon refuses every OCI image reference because it could not build
    its registry client, and says why. `status` stays `ok`: its VMs and golden images still work, so
    deploy checks that care about OCI images should fail on the field. It is absent when the client is
    built, and from servers that predate it.

    `connection_limit_off` is set, saying so, while this daemon's limit of open connections per VM
    (`[network] max_connections_per_vm`) is not in force, because it could not write its table; the
    daemon's log says why, and it tries again every minute. VMs run all the same and `status` stays
    `ok`. It is absent while the limit is in force, on a host without one (macOS), and from servers that
    predate it.

    `disk_numbers_kept` is set while the old disks of so many VMs keep their device number, because cove
    could not finish giving them back. It tries again by itself, `status` stays `ok`, and no other VM is
    held up. The administrators' host state names the VMs. It is absent when there is none, when that
    cannot be told (the host state says so), and from servers that predate it.

    `unknown_port_drop` says whether frames from ports on this daemon's bridge that are neither
    registered nor in `[network] trusted_ports` are dropped: its `state` is `on`, `off` (`ports` names
    the ports that keep it off, `reason` says why) or `not_applicable`. `status` stays `ok`. It is
    absent from servers that predate it.

    `egress_unenforced` is set while this daemon's egress table cannot enforce restricted network
    policies because a bridge netfilter switch (`net.bridge.bridge-nf-call-iptables` or `-ip6tables`) is
    not 1, as the egress repair pass last read it, and names the switch. New restricted policies are
    refused while it is set, and VMs already restricted are not enforced, so deploy checks should fail
    on the field. `status` stays `ok`. It is absent while every switch is on, on a host that does not
    enforce with nftables, and from servers that predate it. It is also set, with the reason, on a host
    whose config asks for enforcement and that cannot give it.

    `egress_enforcing` is `true` while this server's config asks for egress enforcement
    (`[network.egress] enforce`), which is in progress and for a test host only. It is absent otherwise,
    and from servers that predate it.

    `own_memory_swap` is set while cove's own memory can be swapped out, some of it is in swap already,
    or cove cannot tell. It says which, and the step that fixes it, and is up to ten seconds old. A VM
    that runs in cove's own group is named there too: cove's memory is still kept out of swap then, but
    that VM gives back less memory when it is paused. `status` stays `ok`. It is absent while nothing is
    wrong, on a Mac, and from servers that predate it.

    `instance` is the `[daemon] instance_label`, set only on a test instance. It is absent on every
    other server, and from servers that predate it, so test tooling that must not run destructive or
    upgrade checks elsewhere can refuse unless it reads the label it expects.

    Root `GET /health` (no `/api` prefix) answers the identical handler on every listener, for
    infrastructure that cannot be pointed at a prefixed path — it carries no public description (see the
    exclusion list in `crate::openapi`). This `/api/health` operation is the described one, and it is
    reachable only on the external bearer-key listener: the Unix-socket and Warpgate-fronted listeners
    serve this same handler only at the unprefixed root path.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | HealthResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ApiError | CliTooOldBody | HealthResponse]:
    """Health probe (anonymous)

     Anonymous liveness probe: current VM counts, pool availability, uptime, and build/version metadata.
    Load balancers and `cove version`'s server probe use this to confirm the daemon is up and to read
    `min_cli_version` / `api_version` for compatibility.

    `traffic_monitor` says whether auto-pause is configured and whether the traffic monitor it depends
    on is running. The daemon starts even when that monitor fails to load, so deploy checks fail on
    `auto_pause_enabled: true` with any `state` other than `loaded`. Servers that predate the field omit
    it.

    `wake_jump` is `true` while this server's wake jump is active: a plain `ssh` through Warpgate to a
    hibernated VM then waits while the VM wakes. It is absent when the jump is off or not registered,
    and from servers that predate it.

    `oci_refused` is set while this daemon refuses every OCI image reference because it could not build
    its registry client, and says why. `status` stays `ok`: its VMs and golden images still work, so
    deploy checks that care about OCI images should fail on the field. It is absent when the client is
    built, and from servers that predate it.

    `connection_limit_off` is set, saying so, while this daemon's limit of open connections per VM
    (`[network] max_connections_per_vm`) is not in force, because it could not write its table; the
    daemon's log says why, and it tries again every minute. VMs run all the same and `status` stays
    `ok`. It is absent while the limit is in force, on a host without one (macOS), and from servers that
    predate it.

    `disk_numbers_kept` is set while the old disks of so many VMs keep their device number, because cove
    could not finish giving them back. It tries again by itself, `status` stays `ok`, and no other VM is
    held up. The administrators' host state names the VMs. It is absent when there is none, when that
    cannot be told (the host state says so), and from servers that predate it.

    `unknown_port_drop` says whether frames from ports on this daemon's bridge that are neither
    registered nor in `[network] trusted_ports` are dropped: its `state` is `on`, `off` (`ports` names
    the ports that keep it off, `reason` says why) or `not_applicable`. `status` stays `ok`. It is
    absent from servers that predate it.

    `egress_unenforced` is set while this daemon's egress table cannot enforce restricted network
    policies because a bridge netfilter switch (`net.bridge.bridge-nf-call-iptables` or `-ip6tables`) is
    not 1, as the egress repair pass last read it, and names the switch. New restricted policies are
    refused while it is set, and VMs already restricted are not enforced, so deploy checks should fail
    on the field. `status` stays `ok`. It is absent while every switch is on, on a host that does not
    enforce with nftables, and from servers that predate it. It is also set, with the reason, on a host
    whose config asks for enforcement and that cannot give it.

    `egress_enforcing` is `true` while this server's config asks for egress enforcement
    (`[network.egress] enforce`), which is in progress and for a test host only. It is absent otherwise,
    and from servers that predate it.

    `own_memory_swap` is set while cove's own memory can be swapped out, some of it is in swap already,
    or cove cannot tell. It says which, and the step that fixes it, and is up to ten seconds old. A VM
    that runs in cove's own group is named there too: cove's memory is still kept out of swap then, but
    that VM gives back less memory when it is paused. `status` stays `ok`. It is absent while nothing is
    wrong, on a Mac, and from servers that predate it.

    `instance` is the `[daemon] instance_label`, set only on a test instance. It is absent on every
    other server, and from servers that predate it, so test tooling that must not run destructive or
    upgrade checks elsewhere can refuse unless it reads the label it expects.

    Root `GET /health` (no `/api` prefix) answers the identical handler on every listener, for
    infrastructure that cannot be pointed at a prefixed path — it carries no public description (see the
    exclusion list in `crate::openapi`). This `/api/health` operation is the described one, and it is
    reachable only on the external bearer-key listener: the Unix-socket and Warpgate-fronted listeners
    serve this same handler only at the unprefixed root path.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CliTooOldBody | HealthResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ApiError | CliTooOldBody | HealthResponse | None:
    """Health probe (anonymous)

     Anonymous liveness probe: current VM counts, pool availability, uptime, and build/version metadata.
    Load balancers and `cove version`'s server probe use this to confirm the daemon is up and to read
    `min_cli_version` / `api_version` for compatibility.

    `traffic_monitor` says whether auto-pause is configured and whether the traffic monitor it depends
    on is running. The daemon starts even when that monitor fails to load, so deploy checks fail on
    `auto_pause_enabled: true` with any `state` other than `loaded`. Servers that predate the field omit
    it.

    `wake_jump` is `true` while this server's wake jump is active: a plain `ssh` through Warpgate to a
    hibernated VM then waits while the VM wakes. It is absent when the jump is off or not registered,
    and from servers that predate it.

    `oci_refused` is set while this daemon refuses every OCI image reference because it could not build
    its registry client, and says why. `status` stays `ok`: its VMs and golden images still work, so
    deploy checks that care about OCI images should fail on the field. It is absent when the client is
    built, and from servers that predate it.

    `connection_limit_off` is set, saying so, while this daemon's limit of open connections per VM
    (`[network] max_connections_per_vm`) is not in force, because it could not write its table; the
    daemon's log says why, and it tries again every minute. VMs run all the same and `status` stays
    `ok`. It is absent while the limit is in force, on a host without one (macOS), and from servers that
    predate it.

    `disk_numbers_kept` is set while the old disks of so many VMs keep their device number, because cove
    could not finish giving them back. It tries again by itself, `status` stays `ok`, and no other VM is
    held up. The administrators' host state names the VMs. It is absent when there is none, when that
    cannot be told (the host state says so), and from servers that predate it.

    `unknown_port_drop` says whether frames from ports on this daemon's bridge that are neither
    registered nor in `[network] trusted_ports` are dropped: its `state` is `on`, `off` (`ports` names
    the ports that keep it off, `reason` says why) or `not_applicable`. `status` stays `ok`. It is
    absent from servers that predate it.

    `egress_unenforced` is set while this daemon's egress table cannot enforce restricted network
    policies because a bridge netfilter switch (`net.bridge.bridge-nf-call-iptables` or `-ip6tables`) is
    not 1, as the egress repair pass last read it, and names the switch. New restricted policies are
    refused while it is set, and VMs already restricted are not enforced, so deploy checks should fail
    on the field. `status` stays `ok`. It is absent while every switch is on, on a host that does not
    enforce with nftables, and from servers that predate it. It is also set, with the reason, on a host
    whose config asks for enforcement and that cannot give it.

    `egress_enforcing` is `true` while this server's config asks for egress enforcement
    (`[network.egress] enforce`), which is in progress and for a test host only. It is absent otherwise,
    and from servers that predate it.

    `own_memory_swap` is set while cove's own memory can be swapped out, some of it is in swap already,
    or cove cannot tell. It says which, and the step that fixes it, and is up to ten seconds old. A VM
    that runs in cove's own group is named there too: cove's memory is still kept out of swap then, but
    that VM gives back less memory when it is paused. `status` stays `ok`. It is absent while nothing is
    wrong, on a Mac, and from servers that predate it.

    `instance` is the `[daemon] instance_label`, set only on a test instance. It is absent on every
    other server, and from servers that predate it, so test tooling that must not run destructive or
    upgrade checks elsewhere can refuse unless it reads the label it expects.

    Root `GET /health` (no `/api` prefix) answers the identical handler on every listener, for
    infrastructure that cannot be pointed at a prefixed path — it carries no public description (see the
    exclusion list in `crate::openapi`). This `/api/health` operation is the described one, and it is
    reachable only on the external bearer-key listener: the Unix-socket and Warpgate-fronted listeners
    serve this same handler only at the unprefixed root path.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CliTooOldBody | HealthResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
