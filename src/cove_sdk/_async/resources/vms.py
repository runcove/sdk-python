"""``client.vms``: VM lifecycle, ports and invites, monitoring, streamed and buffered exec.

``exec`` streams a command's output (``exec_collect`` gathers it) and ``stream_console`` tails the
serial console, both over SSE (``_streams``); ``exec_with_secrets`` posts to the dedicated
``/exec-with-secrets`` route (the selector-on-``/exec`` form is refused from API version 5, so
this SDK never sends it).
"""

from __future__ import annotations

import base64
import builtins
from collections.abc import AsyncIterator, Iterable, Mapping, Sequence
from typing import Any, cast

from ..._args import build_body, opt
from ..._colour import async_sleep, monotonic
from ..._generated.api.attention import (
    clear_vm_attention,
    get_vm_attention,
    raise_vm_attention,
)
from ..._generated.api.monitoring import (
    exec_vm_with_secrets,
    get_vm_console,
    get_vm_stats,
    get_vm_telemetry,
    list_vm_events,
    list_vm_processes,
)
from ..._generated.api.proxy import (
    create_vm_port,
    create_vm_port_invite,
    delete_vm_port,
    get_vm_url,
    list_vm_invites,
    list_vm_ports,
    revoke_vm_invite,
    set_vm_port_public,
)
from ..._generated.api.vms import (
    accept_vm_owner_offer,
    clone_vm,
    connect_vm,
    create_vm,
    delete_vm,
    get_vm,
    get_vm_owner_offer,
    grant_vm_access,
    list_shared_vms,
    list_vm_access,
    list_vms,
    offer_vm_owner,
    pause_vm,
    recover_vm,
    rename_vm,
    resize_vm,
    resume_vm,
    revoke_vm_access,
    start_vm,
    stop_vm,
    wake_vm,
    withdraw_vm_owner_offer,
)
from ..._generated.models import (
    AddPortRequest,
    AttentionStatus,
    CloneRequest,
    CloneResponse,
    ConnectionInfo,
    CreateInviteRequest,
    CreateVmRequest,
    CreateVmResponse,
    ExecOutputDto,
    ExecWithSecretsRequest,
    GrantShareOutcome,
    GrantShareRequest,
    OfferVmOwnerRequest,
    OwnerAcceptDto,
    OwnerOfferDetailDto,
    OwnerOfferDto,
    ProxyInvite,
    ProxyPortInfo,
    ProxyUrlInfo,
    RaiseAttentionRequest,
    RaiseOutcome,
    RemovalResponse,
    RenameVmRequest,
    ResizeRequest,
    ResizeResult,
    RevokeShareOutcome,
    SetPortPublicResponse,
    SetPublicRequest,
    SharedVmSummary,
    ShareEntry,
    StopVmAnswer,
    VmConsole,
    VmDetail,
    VmEvent,
    VmEventsPage,
    VmProcess,
    VmStats,
    VmSummary,
    VmSummaryPage,
    VmTelemetrySeries,
    WakeRequest,
)
from ..._operations import operation
from ...errors import CoveDecodeError, CoveError, CoveTimeoutError
from ...streams import (
    ExecError,
    ExecExit,
    ExecPaused,
    ExecResult,
    ExecStderr,
    ExecStdout,
)
from .._pagination import paginate
from .files import Files
from .._streams import EventStream, ExecStream, decode_console
from .._transport import (
    CLIENT_DEFAULT,
    AsyncCoveTransport,
    CallTimeout,
    TimeoutArg,
    api_path,
)


EXEC_STDIN_MIN_API_VERSION: int = 8
"""First server API version that takes exec stdin (``stdin``, ``stdin_b64``). An older server
ignores both fields and would run the command on empty input, so an exec with stdin first reads
the server's version and raises :class:`~cove_sdk.CoveError` below this. Equal to the server's
``EXEC_STDIN_API_VERSION``; ``cove/cove-cli/tests/version_drift.rs`` checks the two stay equal."""

class Vms:
    """``client.vms`` — VM lifecycle, ports, monitoring. Scopes are named per method."""

    files: Files
    """Single-file transfer in and out of a running VM: ``stat``, ``download``, ``upload``."""

    def __init__(self, transport: AsyncCoveTransport) -> None:
        self._t = transport
        self.files = Files(transport)

    # -- listing and lifecycle -------------------------------------------------------------------

    @operation("listVms")
    async def list(
        self,
        *,
        state: str | None = None,
        tag: str | Sequence[str] | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> VmSummaryPage:
        """One page of the VMs visible to the caller, ordered by name. Scope ``vms:read``.

        One page is not every VM: use :meth:`iter` for "all my VMs". ``state`` is a
        ``VmState`` value (``"running"``, ``"stopped"``, ...). ``tag`` is ``key=value`` with a
        non-empty key, or a list of them: only VMs carrying every one are listed. ``limit`` is at
        least 1. A filter value the server cannot apply is refused
        with a 400 ``validation_failed`` naming the parameter, never ignored; so is a query key
        other than ``state``, ``tag``, ``limit`` and ``cursor``.
        """
        tags = [tag] if isinstance(tag, str) else None if tag is None else builtins.list(tag)
        page = await self._t.call(
            list_vms,
            state=opt(state),
            tag=opt(tags),
            limit=opt(limit),
            cursor=opt(cursor),
            timeout=timeout,
        )
        return cast(VmSummaryPage, page)

    async def iter(
        self,
        *,
        state: str | None = None,
        tag: str | Sequence[str] | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> AsyncIterator[VmSummary]:
        """Every VM visible to the caller, following ``next_cursor``. Scope ``vms:read``.

        ``limit`` is the page size; ``timeout`` applies to each page.
        """

        async def fetch(c: str | None) -> VmSummaryPage:
            return await self.list(
                state=state, tag=tag, limit=limit, cursor=c, timeout=timeout
            )

        async for vm in paginate(fetch, "vms", cursor=cursor):
            yield vm

    @operation("createVm")
    async def create(
        self,
        body: CreateVmRequest | Mapping[str, Any] | None = None,
        *,
        timeout: CallTimeout = CLIENT_DEFAULT,
        **fields: Any,
    ) -> CreateVmResponse:
        """Create a VM. Scope ``vms:write``.

        Fields are ``CreateVmRequest``'s (``name``, ``image``, ``cpus``, ``memory_mb``,
        ``initial_tags`` as a ``{key: value}`` map, ...), as keywords or as ``body``. The server
        answers 202 and creates in the background: follow with :meth:`wait_for_state`.
        """
        req = build_body(CreateVmRequest, body, fields)
        return cast(
            CreateVmResponse, await self._t.call(create_vm, body=req, timeout=timeout)
        )

    @operation("getVm")
    async def get(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> VmDetail:
        """One VM. Scope ``vms:read``. A VM that exists but is not yours is a 404, like a missing one.

        For 5 minutes after your own create of ``name`` was accepted and then failed, the failure's
        own error is raised in place of the 404: :class:`~cove_sdk.ConflictError` for a refusal by
        admission or a quota, :class:`~cove_sdk.ServerError` for a host with no room (503) or a
        create that failed (500). The server marks that answer with the header
        ``x-cove-create-failed: 1``.
        """
        vm = await self._t.call(get_vm, path={"name": name}, timeout=timeout)
        return cast(VmDetail, vm)

    @operation("deleteVm")
    async def delete(self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT) -> None:
        """Delete a VM (202: continues in the background). Scope ``vms:write``."""
        await self._t.call(delete_vm, path={"name": name}, timeout=timeout)

    @operation("stopVm")
    async def stop(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> StopVmAnswer:
        """Stop a VM (graceful, asynchronous). Scope ``vms:write``. 409 from an invalid state.

        Returns the server's answer: ``schedules_deletion`` is true when this stop deletes the
        VM (an ephemeral VM stopped by a caller who may delete it), with a sentence in
        ``message``. A server that predates the answer replies with an empty 202, read as
        ``schedules_deletion=False``. 403 when the VM is ephemeral and the caller may not
        delete it.

        ``stop_timeout_secs`` is the time the guest gets to shut down. When it runs out, Cove
        cuts the VM's power, and the stopped VM's detail (``get``) says so in
        ``stopped_because``.
        """
        try:
            answer = await self._t.call(stop_vm, path={"name": name}, timeout=timeout)
        except CoveDecodeError as exc:
            # A server older than the stop answer replies with an empty 202.
            if not exc.body.strip():
                return StopVmAnswer(schedules_deletion=False)
            raise
        return cast(StopVmAnswer, answer)

    @operation("startVm")
    async def start(self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT) -> None:
        """Start a stopped VM. Scope ``vms:write``. 409 from an invalid state or admission."""
        await self._t.call(start_vm, path={"name": name}, timeout=timeout)

    @operation("pauseVm")
    async def pause(self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT) -> None:
        """Pause a running VM. Scope ``vms:write``."""
        await self._t.call(pause_vm, path={"name": name}, timeout=timeout)

    @operation("resumeVm")
    async def resume(self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT) -> None:
        """Resume a paused VM. Scope ``vms:write``."""
        await self._t.call(resume_vm, path={"name": name}, timeout=timeout)

    @operation("recoverVm")
    async def recover(self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT) -> None:
        """Return a ``failed`` VM to ``stopped`` so :meth:`start` can boot it from its disk.

        Scope ``vms:write``. 409 when the VM is not failed, its hypervisor process may still
        run, or its disk is missing (delete it instead).
        """
        await self._t.call(recover_vm, path={"name": name}, timeout=timeout)

    @operation("wakeVm")
    async def wake(
        self,
        name: str,
        body: WakeRequest | Mapping[str, Any] | None = None,
        *,
        timeout: CallTimeout = CLIENT_DEFAULT,
        **fields: Any,
    ) -> None:
        """Wake a VM from ``checkpoint_id`` or the latest checkpoint. Scope ``vms:write``.

        A hibernated VM wakes from a checkpoint with memory; a stopped VM wakes from a disk-only
        one, whose disk replaces the VM's. Without ``checkpoint_id``, a stopped VM whose latest
        checkpoint is disk-only, or a hibernated VM whose disk was written after it was
        hibernated, is refused with 409 ``disk_rollback_not_named`` and nothing changes: call
        ``start`` to boot the current disk, or pass the checkpoint's id to roll back.

        Waking discards the VM's current disk: every write since the checkpoint is lost, so
        checkpoint first to keep it. Naming an older checkpoint on a hibernated VM rolls back its
        disk and memory too.
        """
        req = build_body(WakeRequest, body, fields)
        await self._t.call(wake_vm, path={"name": name}, body=req, timeout=timeout)

    @operation("resizeVm")
    async def resize(
        self,
        name: str,
        body: ResizeRequest | Mapping[str, Any] | None = None,
        *,
        timeout: CallTimeout = CLIENT_DEFAULT,
        **fields: Any,
    ) -> ResizeResult:
        """Resize ``cpus``/``memory_mb`` (running) or grow ``disk_size_gb`` (stopped). Scope ``vms:write``.

        ``restart=True`` lets it reboot the VM to go below the vCPUs it booted with; without it
        a resize never reboots. ``force=True`` shrinks memory even below what the guest is using,
        which is otherwise refused (422, naming the smallest size allowed), as is a shrink whose
        guest memory cannot be read.

        ``partial`` true (with ``reason``) means the VM did not reach the size asked for: a
        memory shrink the guest could not give back, or, with ``restart``, a grow after the
        restart's start that failed (``restart`` is ``"restarted"``; off a Mac, resize again
        without ``restart`` to retry the grow). A Mac starts the VM at its new vCPU count and
        memory (its boot size), so nothing grows after the start there, and a resize without
        ``restart`` cannot make up a size the VM came up without. On a Mac a running VM's
        ``cpus`` or ``memory_mb`` change only with ``restart``; a memory grow that would leave
        the Mac short of free memory is refused before the stop, and a warning is in ``warnings``.
        """
        req = build_body(ResizeRequest, body, fields)
        result = await self._t.call(
            resize_vm, path={"name": name}, body=req, timeout=timeout
        )
        return cast(ResizeResult, result)

    @operation("cloneVm")
    async def clone(
        self,
        source: str,
        body: CloneRequest | Mapping[str, Any] | None = None,
        *,
        timeout: CallTimeout = CLIENT_DEFAULT,
        **fields: Any,
    ) -> CloneResponse:
        """Clone ``source`` as ``new_vm_name`` (optionally from ``source_checkpoint_id``). Scope ``vms:write``."""
        req = build_body(CloneRequest, body, fields)
        result = await self._t.call(
            clone_vm, path={"source": source}, body=req, timeout=timeout
        )
        return cast(CloneResponse, result)

    @operation("renameVm")
    async def rename(
        self,
        name: str,
        body: RenameVmRequest | Mapping[str, Any] | None = None,
        *,
        timeout: CallTimeout = CLIENT_DEFAULT,
        **fields: Any,
    ) -> VmDetail:
        """Rename VM ``name`` to ``new_name``. Scope ``vms:write``.

        The caller needs the permission to delete the VM (otherwise 404, like a missing VM). The VM
        keeps its id, disk, state and everything attached to it, and a running VM keeps running;
        its SSH and HTTP addresses, DNS name and hostname move to the new name, and the old name
        goes into the same cooldown a deleted VM's name does. Returns the VM's detail under its new
        name. When the new name no longer leads the caller to the VM by the time the rename is
        done, the body is partial: ``vm_id``, ``name`` and ``state`` (and the degraded flags) are
        set, and every other field is an empty string, zero or its default.

        400 ``invalid_vm_name`` when ``new_name`` breaks the name rule, is the VM's own name or is
        held by a bastion target. A 409 :class:`~cove_sdk.ConflictError` is either a taken name
        (``code == "vm_name_taken"``, ``retry_after_secs`` set while the name is in its cooldown,
        ``None`` when another VM holds it) or ``invalid_state_transition`` (the VM is being created
        or deleted, or another operation or an earlier rename is still running on it: retry
        shortly). 502 with ``code == "unavailable"`` means the access proxy refused and the rename was
        undone, so the VM keeps its name; a 502 or 504 with ``internal_error`` is a remote core's
        answer that was unreadable or never came whole, so the rename may have happened. 503 means
        it failed and was undone, or is being undone in the background. After a 502 with
        ``internal_error``, a 504 or a 503, read the VM's name before retrying.
        """
        req = build_body(RenameVmRequest, body, fields)
        vm = await self._t.call(
            rename_vm, path={"name": name}, body=req, timeout=timeout
        )
        return cast(VmDetail, vm)

    @operation("connectVm")
    async def connect(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> ConnectionInfo:
        """Mint an SSH connection ticket. Scope ``vms:exec``, as the ticket opens a shell."""
        info = await self._t.call(connect_vm, path={"name": name}, timeout=timeout)
        return cast(ConnectionInfo, info)

    async def wait_for_state(
        self,
        name: str,
        states: str | Iterable[str],
        *,
        timeout: float,
        interval: float = 1.0,
    ) -> VmDetail:
        """Poll :meth:`get` until the VM's state is one of ``states``; return that ``VmDetail``.

        ``timeout`` is the whole wait, in seconds, and bounds each poll too; when it passes,
        :class:`~cove_sdk.CoveTimeoutError` names the last state seen. Errors from ``get`` propagate
        at once: a create that was accepted and then failed raises its own error, such as a
        :class:`~cove_sdk.ServerError` for a host with no room, not a 404. A VM that settles in a
        state not in ``states`` -- ``failed`` or ``deleted``, say -- is not an error here: polling
        goes on until the deadline, and the ``CoveTimeoutError`` then names that last state.
        """
        wanted = {states} if isinstance(states, str) else set(states)
        deadline = monotonic() + timeout
        last = "none: no poll finished"
        while True:
            remaining = deadline - monotonic()
            if remaining <= 0:
                raise CoveTimeoutError(
                    f"VM {name!r} did not reach {sorted(wanted)} within {timeout}s;"
                    f" last state {last}"
                )
            vm = await self.get(name, timeout=remaining)
            if str(vm.state) in wanted:
                return vm
            last = repr(str(vm.state))
            await async_sleep(max(0.0, min(interval, deadline - monotonic())))

    # -- proxy: URLs, ports, invites -------------------------------------------------------------

    @operation("getVmUrl")
    async def get_url(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> ProxyUrlInfo:
        """The VM's SSH URL and per-port HTTPS URLs. Scope ``vms:read``."""
        info = await self._t.call(get_vm_url, path={"name": name}, timeout=timeout)
        return cast(ProxyUrlInfo, info)

    @operation("createVmPort")
    async def add_port(
        self, name: str, port: int, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> ProxyPortInfo | None:
        """Expose guest ``port`` through the HTTPS proxy. Scope ``ports:write``.

        Idempotent: a port that is already published (a retry, or the primary port) is
        returned as it stands, unchanged. Returns the port and its URL; ``None`` from a
        server older than API version 7, which answers without a body.
        """
        req = build_body(AddPortRequest, None, {"port": port})
        try:
            info = await self._t.call(
                create_vm_port, path={"name": name}, body=req, timeout=timeout
            )
        except CoveDecodeError as exc:
            # A server older than API version 7 answers a publish with an empty 201 or 200.
            if not exc.body.strip():
                return None
            raise
        return cast(ProxyPortInfo | None, info)

    @operation("deleteVmPort")
    async def remove_port(
        self, name: str, port: int, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> RemovalResponse | None:
        """Stop exposing ``port``. Scope ``ports:write``.

        Idempotent: ``existed`` is ``False`` when the port was not published. ``None``
        from a server older than API version 7, which does not say.
        """
        out = await self._t.call(
            delete_vm_port, path={"name": name, "port": port}, timeout=timeout
        )
        return cast(RemovalResponse | None, out)

    @operation("setVmPortPublic")
    async def set_port_public(
        self,
        name: str,
        port: int,
        public: bool,
        *,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> SetPortPublicResponse | None:
        """Turn unauthenticated access to ``port`` on or off. Scope ``ports:write``.

        The change is made once this returns. ``warnings`` in the answer says what else to
        know, such as a port made private that may still be open at the gateway. ``None``
        does not mean "no warnings": it comes from an older server, which answers without a
        body and cannot say whether the gateway has followed.
        """
        req = build_body(SetPublicRequest, None, {"public": public})
        try:
            out = await self._t.call(
                set_vm_port_public,
                path={"name": name, "port": port},
                body=req,
                timeout=timeout,
            )
        except CoveDecodeError as exc:
            # Only an older server's empty 200; any other unreadable body still raises.
            if exc.status == 200 and exc.body == "":
                return None
            raise
        return cast(SetPortPublicResponse | None, out)

    @operation("listVmPorts")
    async def list_ports(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> builtins.list[ProxyPortInfo]:
        """Every registered port and its exposure. Scope ``ports:read``."""
        ports = await self._t.call(list_vm_ports, path={"name": name}, timeout=timeout)
        return cast(builtins.list[ProxyPortInfo], ports)

    @operation("createVmPortInvite")
    async def create_invite(
        self,
        name: str,
        port: int,
        *,
        ttl_secs: int,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> ProxyInvite:
        """A share link to ``port`` valid for ``ttl_secs``. Scope ``ports:write``."""
        req = build_body(CreateInviteRequest, None, {"ttl_secs": ttl_secs})
        invite = await self._t.call(
            create_vm_port_invite,
            path={"name": name, "port": port},
            body=req,
            timeout=timeout,
        )
        return cast(ProxyInvite, invite)

    @operation("listVmInvites")
    async def list_invites(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> builtins.list[ProxyInvite]:
        """The VM's active invite links. Scope ``ports:read``."""
        invites = await self._t.call(
            list_vm_invites, path={"name": name}, timeout=timeout
        )
        return cast(builtins.list[ProxyInvite], invites)

    @operation("revokeVmInvite")
    async def revoke_invite(
        self, name: str, invite_id: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> None:
        """Revoke an invite link. Scope ``ports:write``."""
        await self._t.call(
            revoke_vm_invite,
            path={"name": name, "invite_id": invite_id},
            timeout=timeout,
        )

    # -- attention: the "needs a person" signal ---------------------------------------------------

    @operation("raiseVmAttention")
    async def raise_attention(
        self, name: str, reason: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> RaiseOutcome:
        """Say VM ``name`` needs a person, with a one-line ``reason``. Scope ``attention:write``.

        People who can see the VM see a "Needs you" badge on it in the web app, and ``reason`` on
        the VM's page as plain text, labelled with this key. Cove sends no notification. The caller
        also needs the VM's SSH right; without it the answer is the unknown-VM 404.

        One signal per VM: a raise with a different ``reason`` replaces it, and a raise of the
        reason already shown moves its expiry (``refreshed`` is ``True``). It lasts 12 hours from the
        last raise and ends sooner when it is cleared, the VM stops, hibernates or is deleted, or
        this key is revoked. A raise on the same VM within 10 seconds of the last one, or the 61st
        by one key within an hour, is a 429 :class:`~cove_sdk.RateLimitError`.

        422 ``validation_failed`` (nothing stored) when ``reason`` is empty after trimming, longer
        than 200 characters or 800 bytes, or holds a control character (a newline, tab or ESC
        included) or a Unicode format character (a bidi override, a zero-width character).
        """
        req = build_body(RaiseAttentionRequest, None, {"reason": reason})
        out = await self._t.call(
            raise_vm_attention, path={"name": name}, body=req, timeout=timeout
        )
        return cast(RaiseOutcome, out)

    @operation("getVmAttention")
    async def get_attention(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> AttentionStatus:
        """Whether VM ``name`` has a "needs a person" signal up, and since when. Scope ``vms:read``.

        ``needs_a_person`` and, when true, ``raised_at``. The reason is not part of the answer: no
        API key can read it, it is shown to people in the web app.
        """
        status = await self._t.call(
            get_vm_attention, path={"name": name}, timeout=timeout
        )
        return cast(AttentionStatus, status)

    @operation("clearVmAttention")
    async def clear_attention(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> RemovalResponse:
        """Clear VM ``name``'s "needs a person" signal. Scope ``attention:write``.

        Idempotent: ``existed`` is ``True`` when there was a signal and ``False`` when there was
        not. The caller also needs the VM's SSH right; without it the answer is the unknown-VM 404.
        """
        out = await self._t.call(
            clear_vm_attention, path={"name": name}, timeout=timeout
        )
        return cast(RemovalResponse, out)

    # -- monitoring ------------------------------------------------------------------------------

    @operation("listVmProcesses")
    async def processes(
        self,
        name: str,
        *,
        top: int | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> builtins.list[VmProcess]:
        """The guest's top processes. Scope ``vms:exec`` (process names are guest content)."""
        procs = await self._t.call(
            list_vm_processes, path={"name": name}, top=opt(top), timeout=timeout
        )
        return cast(builtins.list[VmProcess], procs)

    @operation("getVmStats")
    async def stats(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> VmStats:
        """Point-in-time guest stats. Scope ``vms:read``."""
        stats = await self._t.call(get_vm_stats, path={"name": name}, timeout=timeout)
        return cast(VmStats, stats)

    @operation("getVmConsole")
    async def console(
        self,
        name: str,
        *,
        lines: int | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> VmConsole:
        """The tail of the serial console. Scope ``vms:exec`` (console output is guest content)."""
        console = await self._t.call(
            get_vm_console, path={"name": name}, lines=opt(lines), timeout=timeout
        )
        return cast(VmConsole, console)

    @operation("getVmTelemetry")
    async def telemetry(
        self,
        name: str,
        *,
        from_: int | None = None,
        to: int | None = None,
        step: int | None = None,
        limit: int | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> VmTelemetrySeries:
        """The VM's telemetry series (``from_`` is sent as ``from``). Scope ``vms:read``."""
        series = await self._t.call(
            get_vm_telemetry,
            path={"name": name},
            from_=opt(from_),
            to=opt(to),
            step=opt(step),
            limit=opt(limit),
            timeout=timeout,
        )
        return cast(VmTelemetrySeries, series)

    @operation("listVmEvents")
    async def events_log(
        self,
        name: str,
        *,
        cursor: str | None = None,
        limit: int | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> VmEventsPage:
        """One page of the VM's event log. Scope ``vms:read``."""
        page = await self._t.call(
            list_vm_events,
            path={"name": name},
            cursor=opt(cursor),
            limit=opt(limit),
            timeout=timeout,
        )
        return cast(VmEventsPage, page)

    async def iter_events_log(
        self,
        name: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> AsyncIterator[VmEvent]:
        """Every entry of the VM's event log, following ``next_cursor``. Scope ``vms:read``."""

        async def fetch(c: str | None) -> VmEventsPage:
            return await self.events_log(name, cursor=c, limit=limit, timeout=timeout)

        async for event in paginate(fetch, "events", cursor=cursor):
            yield event

    @operation("execVmWithSecrets")
    async def exec_with_secrets(
        self,
        name: str,
        *,
        command: Sequence[str],
        selector: Any,
        timeout_secs: int | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> ExecOutputDto:
        """Run ``command`` with the ``selector``'s secrets injected; buffered. Scope ``vms:exec``.

        ``selector`` is an ``InjectSelector`` model or its JSON shape. Every secret on the VM:
        ``{"kind": "all"}``. A named subset: ``{"kind": "subset", "names": ["API_KEY"]}``.
        The setup-only secrets stored under a tag: ``{"kind": "setup_tag", "tag": "bootstrap"}``.
        ``timeout_secs`` is the deadline the server puts on the guest command, 30 s when omitted and
        at most 3600 (the server refuses a larger value with 400 ``validation_failed``).
        Past it the guest SIGKILLs the command's whole process group and the result has
        ``exit_code`` 124 and ``timed_out`` true, with the output written before then; a
        ``setup_tag`` selector's secrets are still wiped. A command that exits 124 on its own has
        ``timed_out`` false. ``timeout`` is this client's bound on the whole buffered request, so
        keep it longer than ``timeout_secs``. 503 ``feature_disabled`` when secrets are off.

        A ``setup_tag`` run has two more 503s. ``unavailable`` means the command did not run
        (the wipe its setup secrets owe the guest could not be recorded): run the same call again.
        ``setup_wipe_unconfirmed`` (``SetupWipeUnconfirmedError``) means the command ran, its output
        is not returned, and its setup secrets are deleted from the host while their removal from
        the VM is retried: do not run it again expecting those secrets. When the message says the
        secrets are not confirmed deleted, delete them with ``cove secret unset``. A 500 during a ``setup_tag``
        run means the command may have run (the exec failed after the secrets were sent): do not
        run it again blindly.
        """
        fields: dict[str, Any] = {"command": list(command), "selector": selector}
        if timeout_secs is not None:
            fields["timeout_secs"] = timeout_secs
        req = build_body(ExecWithSecretsRequest, None, fields)
        out = await self._t.call(
            exec_vm_with_secrets, path={"name": name}, body=req, timeout=timeout
        )
        return cast(ExecOutputDto, out)

    # -- streams ---------------------------------------------------------------------------------

    @operation("execVm")
    def exec(
        self,
        name: str,
        *,
        command: Sequence[str],
        timeout_secs: int | None = None,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        login: bool | None = None,
        stdin: str | bytes | None = None,
        timeout: TimeoutArg = None,
    ) -> ExecStream:
        """Run ``command`` in the guest, streaming its output. Scope ``vms:exec``.

        Use the result in a ``with`` block and iterate it: ``ExecStdout``/``ExecStderr`` chunks
        (concatenate verbatim), then exactly one of ``ExecExit``/``ExecError``/``ExecPaused``.
        Nothing is sent until the block is entered. ``timeout_secs`` is the deadline the server
        enforces on the command (30 s when omitted): the guest then SIGKILLs the command and
        everything that stayed in its process group, and the stream ends with ``ExecExit`` code
        124 and ``timed_out`` true. ``timeout`` is this client's: by default only the connect
        phase is bounded, and a number bounds the idle time between chunks.

        The command runs as root in a login-like environment (``HOME=/root``, starting in
        ``/root``). ``cwd`` sets the working directory (relative to the account's home),
        ``env`` adds variables that win over the defaults (at most 128), ``user`` runs it as
        another account in the VM's ``/etc/passwd``, and ``login`` runs it through that
        account's login shell so its profile files apply. A VM whose guest agent predates
        protocol 9 refuses an exec that sets any of them (``ExecError``); one that sets none
        is sent exactly as before.

        ``stdin`` is written to the command's stdin, which is then closed: a ``str`` is sent as
        UTF-8 text (``stdin``), ``bytes`` byte for byte (``stdin_b64``). At most 1 MiB; the
        server refuses more before anything runs. A guest agent older than protocol 10 refuses
        it (``ExecError``) rather than run the command without it. With ``stdin`` set, entering the
        stream first reads the server's API version (a ``GET /api/whoami``) and raises
        :class:`~cove_sdk.CoveError`, sending nothing, below :data:`EXEC_STDIN_MIN_API_VERSION`:
        an older server would drop stdin.
        """
        body: dict[str, object] = {"command": builtins.list(command)}
        if timeout_secs is not None:
            body["timeout_secs"] = timeout_secs
        if cwd is not None:
            body["cwd"] = cwd
        if env is not None:
            body["env"] = dict(env)
        if user is not None:
            body["user"] = user
        if login:
            body["login"] = True  # False is the default: leave it out of a plain exec
        if isinstance(stdin, str):
            body["stdin"] = stdin
        elif stdin is not None:
            body["stdin_b64"] = base64.b64encode(stdin).decode("ascii")
        return ExecStream(
            self._t,
            api_path("/api/vms/{name}/exec", name=name),
            body=body,
            timeout=timeout,
            # An older server would ignore stdin and run the command on empty input.
            min_api_version=EXEC_STDIN_MIN_API_VERSION if stdin is not None else None,
        )

    async def exec_collect(
        self,
        name: str,
        *,
        command: Sequence[str],
        timeout_secs: int | None = None,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        login: bool | None = None,
        stdin: str | bytes | None = None,
        timeout: TimeoutArg = None,
    ) -> ExecResult:
        """Run ``command`` through :meth:`exec` and gather its output. Scope ``vms:exec``.

        Raises :class:`~cove_sdk.errors.CoveError` when the exec ends in ``error`` or ``paused``,
        or when the stream ends without a terminal event. A command killed at its
        ``timeout_secs`` deadline returns ``exit_code`` 124 with ``timed_out`` true (it used to
        raise ``exec failed: command timed out after Ns``).
        """
        stdout: builtins.list[str] = []
        stderr: builtins.list[str] = []
        async with self.exec(
            name,
            command=command,
            timeout_secs=timeout_secs,
            cwd=cwd,
            env=env,
            user=user,
            login=login,
            stdin=stdin,
            timeout=timeout,
        ) as stream:
            async for event in stream:
                if isinstance(event, ExecStdout):
                    stdout.append(event.data)
                elif isinstance(event, ExecStderr):
                    stderr.append(event.data)
                elif isinstance(event, ExecExit):
                    return ExecResult(
                        "".join(stdout), "".join(stderr), event.code, event.timed_out
                    )
                elif isinstance(event, ExecError):
                    raise CoveError(f"exec failed: {event.error}")
                elif isinstance(event, ExecPaused):
                    raise CoveError(
                        "exec interrupted: VM left Running mid-exec "
                        f"({event.reason}, new state: {event.new_state})"
                    )
        raise CoveError("exec stream ended without a terminal event")

    @operation("streamVmConsole")
    def stream_console(
        self,
        name: str,
        *,
        lines: int | None = None,
        reconnect: bool = False,
        timeout: TimeoutArg = None,
    ) -> EventStream[str]:
        """Tail the VM's serial console, one raw line per item. Scope ``vms:exec``.

        ``lines`` historical lines come first (the server's default is 20), then the live tail,
        which goes on until the server ends it: leave the ``with`` block to stop. When the server
        reports that following the console was cut off, the lines sent before that are yielded and
        then :class:`~cove_sdk.CoveConnectionError` is raised with the reason; a clean end just
        ends the iteration. No reconnect by default -- a console tail is not an event log, and a
        reconnect replays the backlog. With ``reconnect=True`` only a clean end reconnects.
        """
        return EventStream(
            self._t,
            api_path("/api/vms/{name}/console/stream", name=name),
            decode=decode_console,
            params={"lines": lines},
            reconnect=reconnect,
            timeout=timeout,
        )

    # -- sharing -----------------------------------------------------------------------------

    @operation("listSharedVms")
    async def shared_with_me(
        self, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> builtins.list[SharedVmSummary]:
        """VMs other people shared with the caller, each with its ``owner``. Scope ``vms:read``."""
        out = await self._t.call(list_shared_vms, timeout=timeout)
        return cast(builtins.list[SharedVmSummary], out)

    @operation("listVmAccess")
    async def access(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> builtins.list[ShareEntry]:
        """Who VM ``name`` is shared with. Its owner and administrators only; anyone else gets the
        404 a missing VM gets. Scope ``access:read``.
        """
        out = await self._t.call(list_vm_access, path={"name": name}, timeout=timeout)
        return cast(builtins.list[ShareEntry], out)

    @operation("grantVmAccess")
    async def share(
        self,
        name: str,
        *,
        subject_type: str,
        subject_id: str,
        role: str,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> GrantShareOutcome:
        """Share VM ``name`` with a user or a team.

        ``subject_type`` is ``"user"`` or ``"team"``, ``subject_id`` the username or team name,
        ``role`` ``"user"`` or ``"collaborator"``. A user must have signed in to the server at
        least once: one it has never seen is refused with 422 ``user_never_signed_in`` and
        nothing is shared. ``user_known`` is ``False`` when the user has no account at the
        access gateway right now; the share still applies when they next sign in. Its owner
        and administrators only; anyone else gets a 404. Scope ``access:write``.
        """
        req = GrantShareRequest(
            subject_type=subject_type, subject_id=subject_id, role=role
        )
        out = await self._t.call(
            grant_vm_access, path={"name": name}, body=req, timeout=timeout
        )
        return cast(GrantShareOutcome, out)

    @operation("revokeVmAccess")
    async def unshare(
        self,
        name: str,
        subject_type: str,
        subject_id: str,
        *,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> RevokeShareOutcome:
        """Stop sharing VM ``name`` with a user or team (``subject_type`` ``"user"`` or
        ``"team"``). ``unconfirmed_edges`` and ``unconfirmed_sessions`` list what the server could
        not yet confirm closed; it keeps retrying them. Scope ``access:write``.
        """
        out = await self._t.call(
            revoke_vm_access,
            path={"name": name, "subject_type": subject_type, "subject_id": subject_id},
            timeout=timeout,
        )
        return cast(RevokeShareOutcome, out)

    # -- owner offer: handing a team VM to another member of its team -----------------------------

    @operation("offerVmOwner")
    async def offer_owner(
        self, name: str, *, recipient: str, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> OwnerOfferDto:
        """Offer VM ``name`` to ``recipient``, another current member of its team. Scope ``access:write``.

        The VM must be owned by a person and attributed to a team. Nothing changes hands until the
        recipient calls :meth:`accept_owner_offer`. The caller is the VM's owner, a fleet
        administrator or an admin of the VM's team, as a person (a session, or a personal API key
        that is not a connected app). The offer lapses after seven days and when the situation it
        rests on changes. The answer's ``notice`` says that anything already copied out of the VM is
        not recalled by the transfer.

        403 the recipient is not a member of the team; 404 absent or not yours (a team or service
        key, a connected app and an agent's restricted sign-in get the same 404); 409 the VM already
        has a pending offer, is still being created, or changed owner or team meanwhile; 422 the VM
        is owned by a team or a service key, has no team, or the recipient already owns it or is a
        team or service account.
        """
        req = build_body(OfferVmOwnerRequest, None, {"recipient": recipient})
        out = await self._t.call(
            offer_vm_owner, path={"name": name}, body=req, timeout=timeout
        )
        return cast(OwnerOfferDto, out)

    @operation("getVmOwnerOffer")
    async def get_owner_offer(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> OwnerOfferDetailDto:
        """VM ``name``'s pending owner offer, and ``who_keeps_access``. Scope ``access:read``.

        ``who_keeps_access`` is everyone who can still SSH into the VM or run commands in it once
        the recipient owns it: all of them will be able to read the recipient's own secrets and
        those of all their teams. ``leaves_project`` says whether the VM would leave a project.
        The offerer side and the recipient may read it. 404 absent, not yours, or no pending offer.
        """
        out = await self._t.call(
            get_vm_owner_offer, path={"name": name}, timeout=timeout
        )
        return cast(OwnerOfferDetailDto, out)

    @operation("withdrawVmOwnerOffer")
    async def withdraw_owner_offer(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> None:
        """End VM ``name``'s pending owner offer. Scope ``access:write``.

        The offerer side (the owner, a fleet administrator, an admin of the team) withdraws it, the
        recipient declines it. Nothing else changes. 404 absent, not yours, or no pending offer.
        """
        await self._t.call(
            withdraw_vm_owner_offer, path={"name": name}, timeout=timeout
        )

    @operation("acceptVmOwnerOffer")
    async def accept_owner_offer(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> OwnerAcceptDto:
        """Accept VM ``name``'s pending owner offer, making the caller its owner. Scope ``access:write``.

        Only the recipient accepts, as a person (their own session or personal API key, not a
        connected app). The VM's secrets are delivered again: the previous owner's leave the VM,
        then the caller's own and those of all their teams arrive, readable by everyone who can get
        into it. ``secrets_redelivery`` says how that went (``delivered``, ``not_running``,
        ``failed`` or ``not_applicable``), ``secrets_failure`` whether the previous owner's
        may still be in the VM (``previous_owner_may_remain``) or the caller's aren't all delivered
        yet (``new_owner_incomplete``), and ``who_keeps_access`` lists everyone who can still SSH or
        exec into the VM. ``left_project`` says whether the VM left a project. 404 absent, no
        pending offer or it lapsed, or the caller may not accept it; 409 the owner, team or offer
        changed meanwhile: read it and retry.
        """
        out = await self._t.call(
            accept_vm_owner_offer, path={"name": name}, timeout=timeout
        )
        return cast(OwnerAcceptDto, out)
