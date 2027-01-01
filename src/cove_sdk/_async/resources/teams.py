"""``client.teams``: teams and their members.

Every listener serves them. Where a method says administrators only, an API key must be an admin
key (``keys.create(admin_key=True)``) of an ``[auth] admins`` user; an ordinary key of that user
acts as the user only.
"""

from __future__ import annotations

import builtins
from collections.abc import Sequence
from typing import cast

from ..._args import opt
from ..._generated.api.meta import (
    create_team,
    create_team_member,
    delete_team,
    delete_team_member,
    list_team_members,
    list_teams,
)
from ..._generated.api.vms import list_team_vms
from ..._generated.models import (
    AddMemberRequest,
    CreateTeamRequest,
    RemoveMemberOutcome,
    TeamDeleteOutcome,
    TeamMemberEntry,
    TeamSummary,
    TeamVmPage,
)
from ..._operations import operation
from .._transport import CLIENT_DEFAULT, AsyncCoveTransport, CallTimeout


class Teams:
    """``client.teams`` — teams, and who is in them."""

    def __init__(self, transport: AsyncCoveTransport) -> None:
        self._t = transport

    @operation("listTeams")
    async def list(
        self, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> builtins.list[TeamSummary]:
        """The caller's teams, each with their own ``role`` in it. Scope ``teams:read``.

        An administrator gets every team; over an API key that takes an admin key
        (``cove key create --admin``) of an administrator. Any other key of a person gets
        the teams that person is in. A team key, a service key and a connected app get 403
        ``admin_required``. ``created_by`` is set only for an administrator.
        """
        out = await self._t.call(list_teams, timeout=timeout)
        return cast(builtins.list[TeamSummary], out)

    @operation("createTeam")
    async def create(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> TeamSummary:
        """Create team ``name``. Administrators only. Scope ``teams:write``."""
        out = await self._t.call(
            create_team, body=CreateTeamRequest(name=name), timeout=timeout
        )
        return cast(TeamSummary, out)

    @operation("deleteTeam")
    async def delete(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> TeamDeleteOutcome:
        """Delete team ``name`` and revoke its team API keys. Administrators only. Scope ``teams:write``.
        A 409 ``ConflictError`` while VMs the team owns are live.
        """
        out = await self._t.call(delete_team, path={"name": name}, timeout=timeout)
        return cast(TeamDeleteOutcome, out)

    @operation("listTeamMembers")
    async def members(
        self, name: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> builtins.list[TeamMemberEntry]:
        """Who is in team ``name``. Administrators and the team's members. Scope ``teams:read``.

        ``added_by`` is set only for an administrator.
        """
        out = await self._t.call(
            list_team_members, path={"name": name}, timeout=timeout
        )
        return cast(builtins.list[TeamMemberEntry], out)

    @operation("createTeamMember")
    async def add_member(
        self, name: str, username: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> None:
        """Add ``username`` to team ``name``. Administrators only. Scope ``teams:write``."""
        await self._t.call(
            create_team_member,
            path={"name": name},
            body=AddMemberRequest(username=username),
            timeout=timeout,
        )

    @operation("deleteTeamMember")
    async def remove_member(
        self, name: str, username: str, *, timeout: CallTimeout = CLIENT_DEFAULT
    ) -> RemoveMemberOutcome:
        """Remove ``username`` from team ``name``. Administrators only. Scope ``teams:write``.

        Team API keys stay valid: they are bound to the team, not to its members.
        """
        out = await self._t.call(
            delete_team_member,
            path={"name": name, "username": username},
            timeout=timeout,
        )
        return cast(RemoveMemberOutcome, out)

    @operation("listTeamVms")
    async def vms(
        self,
        name: str,
        *,
        state: str | None = None,
        tag: str | Sequence[str] | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> TeamVmPage:
        """One page of the VMs attributed to team ``name``, with the team's quota. Scope ``vms:read``.

        For a live member of the team; an administrator may list any team. ``state``, ``tag``,
        ``limit`` and ``cursor`` apply as for ``vms.list``: ordered by name, and ``next_cursor``
        is ``None`` on the last page. The quota is the whole team's, not the page's. A team that
        does not exist, a team you are not (or no longer) a member of, and a request made with a
        team or service API key all raise the same 404 ``NotFoundError``.
        """
        tags = (
            [tag]
            if isinstance(tag, str)
            else None
            if tag is None
            else builtins.list(tag)
        )
        page = await self._t.call(
            list_team_vms,
            path={"name": name},
            state=opt(state),
            tag=opt(tags),
            limit=opt(limit),
            cursor=opt(cursor),
            timeout=timeout,
        )
        return cast(TeamVmPage, page)
