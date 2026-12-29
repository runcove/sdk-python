"""``client.audit``: the audit log."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence
from typing import cast

from ..._args import many, opt
from ..._generated.api.audit import list_audit, list_audit_facets
from ..._generated.models import AuditEntry, AuditFacets, AuditPage
from ..._operations import operation
from .._pagination import paginate
from .._transport import CLIENT_DEFAULT, AsyncCoveTransport, CallTimeout


class Audit:
    """``client.audit`` — who did what, newest first. Scope ``audit:read``."""

    def __init__(self, transport: AsyncCoveTransport) -> None:
        self._t = transport

    @operation("listAudit")
    async def list(
        self,
        *,
        vm: str | Sequence[str] | None = None,
        user: str | Sequence[str] | None = None,
        kind: str | Sequence[str] | None = None,
        kind_group: str | Sequence[str] | None = None,
        key: str | Sequence[str] | None = None,
        key_id: str | Sequence[str] | None = None,
        source_ip: str | Sequence[str] | None = None,
        not_vm: str | Sequence[str] | None = None,
        not_user: str | Sequence[str] | None = None,
        not_kind: str | Sequence[str] | None = None,
        not_kind_group: str | Sequence[str] | None = None,
        not_key: str | Sequence[str] | None = None,
        not_key_id: str | Sequence[str] | None = None,
        not_source_ip: str | Sequence[str] | None = None,
        who: str | None = None,
        team: str | None = None,
        since: str | None = None,
        until: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> AuditPage:
        """One page of audit entries matching every filter given. Scope ``audit:read``.

        Each filter but ``who``, ``team``, ``since``, ``until``, ``limit`` and ``cursor`` takes one
        value or a list, matching any of them. ``who`` (``me``, ``others_on_mine``, ``anyone`` or
        ``self``) picks whose records are read; ``team`` keeps only rows of that team's VMs.
        Each filter has a ``not_`` twin (``not_vm``, ``not_user``, ...) that leaves rows out
        (API version 17; an older server ignores it).
        """
        page = await self._t.call(
            list_audit,
            vm=many(vm),
            user=many(user),
            kind=many(kind),
            kind_group=many(kind_group),
            key=many(key),
            key_id=many(key_id),
            source_ip=many(source_ip),
            not_vm=many(not_vm),
            not_user=many(not_user),
            not_kind=many(not_kind),
            not_kind_group=many(not_kind_group),
            not_key=many(not_key),
            not_key_id=many(not_key_id),
            not_source_ip=many(not_source_ip),
            who=opt(who),
            team=opt(team),
            since=opt(since),
            until=opt(until),
            limit=opt(limit),
            cursor=opt(cursor),
            timeout=timeout,
        )
        return cast(AuditPage, page)

    @operation("listAuditFacets")
    async def facets(
        self,
        column: str,
        *,
        q: str | None = None,
        vm: str | Sequence[str] | None = None,
        user: str | Sequence[str] | None = None,
        kind: str | Sequence[str] | None = None,
        kind_group: str | Sequence[str] | None = None,
        key: str | Sequence[str] | None = None,
        key_id: str | Sequence[str] | None = None,
        source_ip: str | Sequence[str] | None = None,
        not_vm: str | Sequence[str] | None = None,
        not_user: str | Sequence[str] | None = None,
        not_kind: str | Sequence[str] | None = None,
        not_kind_group: str | Sequence[str] | None = None,
        not_key: str | Sequence[str] | None = None,
        not_key_id: str | Sequence[str] | None = None,
        not_source_ip: str | Sequence[str] | None = None,
        who: str | None = None,
        since: str | None = None,
        until: str | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> AuditFacets:
        """The values one column takes under the other filters, each with its count. Scope ``audit:read``.

        ``column`` is one of ``vm``, ``user``, ``kind``, ``key`` or ``time``; ``q`` narrows
        the values by text. The filters are those of :meth:`list`, and the column's own
        filter is left out of its counts.
        ``who`` (``me``, ``others_on_mine``, ``anyone`` or ``self``) picks whose records are
        counted.
        """
        facets = await self._t.call(
            list_audit_facets,
            column=column,
            q=opt(q),
            vm=many(vm),
            user=many(user),
            kind=many(kind),
            kind_group=many(kind_group),
            key=many(key),
            key_id=many(key_id),
            source_ip=many(source_ip),
            not_vm=many(not_vm),
            not_user=many(not_user),
            not_kind=many(not_kind),
            not_kind_group=many(not_kind_group),
            not_key=many(not_key),
            not_key_id=many(not_key_id),
            not_source_ip=many(not_source_ip),
            who=opt(who),
            since=opt(since),
            until=opt(until),
            timeout=timeout,
        )
        return cast(AuditFacets, facets)

    async def iter(
        self,
        *,
        vm: str | Sequence[str] | None = None,
        user: str | Sequence[str] | None = None,
        kind: str | Sequence[str] | None = None,
        kind_group: str | Sequence[str] | None = None,
        key: str | Sequence[str] | None = None,
        key_id: str | Sequence[str] | None = None,
        source_ip: str | Sequence[str] | None = None,
        not_vm: str | Sequence[str] | None = None,
        not_user: str | Sequence[str] | None = None,
        not_kind: str | Sequence[str] | None = None,
        not_kind_group: str | Sequence[str] | None = None,
        not_key: str | Sequence[str] | None = None,
        not_key_id: str | Sequence[str] | None = None,
        not_source_ip: str | Sequence[str] | None = None,
        who: str | None = None,
        team: str | None = None,
        since: str | None = None,
        until: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: CallTimeout = CLIENT_DEFAULT,
    ) -> AsyncIterator[AuditEntry]:
        """Every matching audit entry, following ``next_cursor``."""

        async def fetch(c: str | None) -> AuditPage:
            return await self.list(
                vm=vm,
                user=user,
                kind=kind,
                kind_group=kind_group,
                key=key,
                key_id=key_id,
                source_ip=source_ip,
                not_vm=not_vm,
                not_user=not_user,
                not_kind=not_kind,
                not_kind_group=not_kind_group,
                not_key=not_key,
                not_key_id=not_key_id,
                not_source_ip=not_source_ip,
                who=who,
                team=team,
                since=since,
                until=until,
                limit=limit,
                cursor=c,
                timeout=timeout,
            )

        async for entry in paginate(fetch, "entries", cursor=cursor):
            yield entry
