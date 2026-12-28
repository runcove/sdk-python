from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team_quota import TeamQuota


T = TypeVar("T", bound="TeamSummary")


@_attrs_define
class TeamSummary:
    """One team row for `cove team ls`.

    This is the ONE `TeamSummary` — no server-side duplicate exists
    (`handlers::teams::create_team`/`list_teams` build their `serde_json::json!`
    response by hand from `cove_service::teams::Team`/`TeamWithCount`, which
    carry a `warpgate_role_id` field this wire shape deliberately omits — that
    field is a Warpgate internal (`docs/vocabulary.md`) and must never reach
    the public surface).

        Attributes:
            created_at (datetime.datetime):
            id (str):
            member_count (int):
            name (str):
            created_by (None | str | Unset): The administrator who created the team. `GET /api/teams` sends it only
                to an administrator (a session, or an admin key, of an `[auth] admins`
                user): to anyone else it would name who the administrators are, so the
                field is absent. Creating a team needs an administrator, so the create
                answer always carries it.
            member_rights (bool | None | Unset): Whether this server's `[teams] member_rights` is on: a team's own admin
                may then make or unmake team admins (a Cove administrator always may).
                The web page reads it to grey the Make/Remove team admin buttons for a
                team admin when it is off. A hint only: the server checks every action
                again. Absent from servers that predate it, which the page reads as
                "unknown" and keeps the buttons live.
            quota (None | TeamQuota | Unset):
            role (None | str | Unset): The caller's role in the team, `"admin"`, `"member"` or `"viewer"`. Absent on a row
                a Cove admin sees without being in the team, and from servers that
                predate it (`ProfileSummary::team_admin_of` is the older answer).
            team_admins (list[str] | None | Unset): The usernames of the team's own admins, by name; empty when the team has
                none. The same names, for the same people, as the `admin` rows of
                `GET /api/teams/{name}/members`. Absent when they could not be read just
                now, on the answer to a create, and from servers that predate the field:
                absent means "not known", never "none".
    """

    created_at: datetime.datetime
    id: str
    member_count: int
    name: str
    created_by: None | str | Unset = UNSET
    member_rights: bool | None | Unset = UNSET
    quota: None | TeamQuota | Unset = UNSET
    role: None | str | Unset = UNSET
    team_admins: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.team_quota import TeamQuota

        created_at = self.created_at.isoformat()

        id = self.id

        member_count = self.member_count

        name = self.name

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        member_rights: bool | None | Unset
        if isinstance(self.member_rights, Unset):
            member_rights = UNSET
        else:
            member_rights = self.member_rights

        quota: dict[str, Any] | None | Unset
        if isinstance(self.quota, Unset):
            quota = UNSET
        elif isinstance(self.quota, TeamQuota):
            quota = self.quota.to_dict()
        else:
            quota = self.quota

        role: None | str | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role

        team_admins: list[str] | None | Unset
        if isinstance(self.team_admins, Unset):
            team_admins = UNSET
        elif isinstance(self.team_admins, list):
            team_admins = self.team_admins

        else:
            team_admins = self.team_admins

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "member_count": member_count,
                "name": name,
            }
        )
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if member_rights is not UNSET:
            field_dict["member_rights"] = member_rights
        if quota is not UNSET:
            field_dict["quota"] = quota
        if role is not UNSET:
            field_dict["role"] = role
        if team_admins is not UNSET:
            field_dict["team_admins"] = team_admins

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.team_quota import TeamQuota

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = d.pop("id")

        member_count = d.pop("member_count")

        name = d.pop("name")

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("created_by", UNSET))

        def _parse_member_rights(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        member_rights = _parse_member_rights(d.pop("member_rights", UNSET))

        def _parse_quota(data: object) -> None | TeamQuota | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                quota_type_1 = TeamQuota.from_dict(data)

                return quota_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TeamQuota | Unset, data)

        quota = _parse_quota(d.pop("quota", UNSET))

        def _parse_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role = _parse_role(d.pop("role", UNSET))

        def _parse_team_admins(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                team_admins_type_0 = cast(list[str], data)

                return team_admins_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        team_admins = _parse_team_admins(d.pop("team_admins", UNSET))

        team_summary = cls(
            created_at=created_at,
            id=id,
            member_count=member_count,
            name=name,
            created_by=created_by,
            member_rights=member_rights,
            quota=quota,
            role=role,
            team_admins=team_admins,
        )

        team_summary.additional_properties = d
        return team_summary

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
