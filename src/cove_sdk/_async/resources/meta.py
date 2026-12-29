"""``client.meta``: health, version, who the caller is and what it may do, its sessions, the
usernames, and the API description."""

from __future__ import annotations

import builtins
from typing import Any, cast

from ..._args import opt
from ..._generated.api.meta import (
    get_cli_status,
    get_create_options,
    get_me,
    get_openapi_document,
    get_quota_history,
    health,
    list_my_sign_ins,
    list_sessions,
    list_ssh_keys,
    list_users,
    version,
    whoami,
)
from ..._generated.models import (
    BuildInfo,
    CliStatusResponse,
    CreateOptions,
    GetOpenapiDocumentResponse200,
    HealthResponse,
    ProfileSummary,
    QuotaHistory,
    QuotaHistoryScope,
    Session,
    SignInSummary,
    SshKey,
    WhoamiResponse,
)
from ..._operations import operation
from .._transport import CLIENT_DEFAULT, AsyncCoveTransport, CallTimeout


class Meta:
    """``client.meta`` — the server and the caller."""

    def __init__(self, transport: AsyncCoveTransport) -> None:
        self._t = transport

    @operation("health")
    async def health(self, *, timeout: CallTimeout = CLIENT_DEFAULT) -> HealthResponse:
        """Liveness, uptime and pool availability."""
        result = await self._t.call(health, timeout=timeout)
        return cast(HealthResponse, result)

    @operation("version")
    async def version(self, *, timeout: CallTimeout = CLIENT_DEFAULT) -> BuildInfo:
        """The server's build."""
        result = await self._t.call(version, timeout=timeout)
        return cast(BuildInfo, result)

    @operation("whoami")
    async def whoami(self, *, timeout: CallTimeout = CLIENT_DEFAULT) -> WhoamiResponse:
        """The username the server sees for this credential."""
        result = await self._t.call(whoami, timeout=timeout)
        return cast(WhoamiResponse, result)

    @operation("getMe")
    async def me(self, *, timeout: CallTimeout = CLIENT_DEFAULT) -> ProfileSummary:
        """The caller's profile: roles, key counts, LDAP link, and what this credential may do.

        ``permissions`` is a key's complete scope list (``kind="key"``) or ``kind="session"`` for a
        session, which has no list; ``is_admin`` is the admin checks' answer.
        :func:`cove_sdk.has_scope` reads both for you. Both are absent from servers older than
        them. No scope beyond a valid credential.
        """
        result = await self._t.call(get_me, timeout=timeout)
        return cast(ProfileSummary, result)

    @operation("getCreateOptions")
    async def create_options(
        self,
        *,
        image: str | None = None,
        cpus: int | None = None,
        memory_mb: int | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> CreateOptions:
        """What the caller, a person, may choose for a new VM of this size.

        ``quotas`` are the ones they can charge, their own first, each with what is left and, where
        the create would be refused, why (``refused``). It only reads, and the create decides again.
        What is left out counts as at the create. No scope beyond a valid credential; a team's
        admins are named only to a key with ``teams:read``. A team key and a service key have
        nothing to choose and get ``validation_failed``; an agent's sign-in and a CI sign-in get
        ``resource_not_found``. Served from API version 18; an older server answers 404.
        """
        result = await self._t.call(
            get_create_options,
            image=opt(image),
            cpus=opt(cpus),
            memory_mb=opt(memory_mb),
            timeout=timeout,
        )
        return cast(CreateOptions, result)

    @operation("getQuotaHistory")
    async def quota_history(
        self,
        scope: QuotaHistoryScope | str,
        id: str,
        *,
        days: int | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> QuotaHistory:
        """One quota's daily peaks and limit changes over the last 30 (the default) or 90 days.

        ``scope`` is ``"user"`` with a username as ``id``, or ``"team"`` with a team id. ``daily``
        has the highest memory and disk use of each UTC day, oldest first, each with its limit when
        that peak was first reached; a day with no sample has no row. No scope beyond a valid
        credential: whoever may read the quota may read its history, and anyone else gets the 404 an
        unknown user or team gets. Served from API version 15; an older server answers 404 for every
        quota.
        """
        result = await self._t.call(
            get_quota_history,
            scope=QuotaHistoryScope(scope),
            id=id,
            days=opt(days),
            timeout=timeout,
        )
        return cast(QuotaHistory, result)

    @operation("listSshKeys")
    async def me_keys(
        self, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> builtins.list[SshKey]:
        """The caller's registered SSH public keys."""
        result = await self._t.call(list_ssh_keys, timeout=timeout)
        return cast(builtins.list[SshKey], result)

    @operation("listSessions")
    async def sessions(
        self, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> builtins.list[Session]:
        """The caller's own sign-in sessions, active and past.

        No scope beyond a valid credential: the data is about the caller alone. Revoking a session
        is not offered over an API key (the bearer listener does not serve it).
        """
        result = await self._t.call(list_sessions, timeout=timeout)
        return cast(builtins.list[Session], result)

    @operation("listMySignIns")
    async def sign_ins(
        self, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> builtins.list[SignInSummary]:
        """The caller's live sign-ins, newest first: their own CLI on each machine and each agent they approved.

        No scope beyond a valid credential. A team key, a service key or an agent's sign-in gets
        404. Revoking one is not served on the bearer listener.
        """
        result = await self._t.call(list_my_sign_ins, timeout=timeout)
        return cast(builtins.list[SignInSummary], result)

    @operation("getCliStatus")
    async def cli_status(
        self, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> CliStatusResponse:
        """Whether the caller holds a CLI ticket."""
        result = await self._t.call(get_cli_status, timeout=timeout)
        return cast(CliStatusResponse, result)

    @operation("listUsers")
    async def users(
        self, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> builtins.list[str]:
        """Every username Cove knows, sorted. Scope ``vms:read``.

        Over an API key this full listing also needs an admin key
        (``cove key create --admin``) of an administrator; any other key gets
        403 ``admin_required``. Sessions are unchanged.
        """
        result = await self._t.call(list_users, timeout=timeout)
        return cast(builtins.list[str], result)

    @operation("getOpenapiDocument")
    async def openapi(self, *, timeout: CallTimeout = CLIENT_DEFAULT) -> dict[str, Any]:
        """The server's OpenAPI 3.1 description of itself, parsed into a ``dict``.

        The same contract as the matching release's ``sdk/openapi.yaml``. Served without a
        credential.
        """
        result = await self._t.call(get_openapi_document, timeout=timeout)
        return cast(GetOpenapiDocumentResponse200, result).to_dict()
