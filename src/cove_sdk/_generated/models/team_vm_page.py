from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.team_quota import TeamQuota
    from ..models.team_vm import TeamVm


T = TypeVar("T", bound="TeamVmPage")


@_attrs_define
class TeamVmPage:
    """One page of `GET /api/teams/{name}/vms`: the team's VMs plus the team's
    quota limits and current use (VMs, vCPU, memory, disk) as
    `TeamQuota`. Ordering and paging are those of `GET /api/vms`: `name` ascending, `next_cursor` `null` on the last
    page;
    the quota is the whole team's, not the page's.

        Attributes:
            next_cursor (None | str):
            quota (TeamQuota): Per-team quota usage + caps, four dimensions — same shape as
                [`UserQuota`]. Populated by `QuotaChecker::team_summary` for the
                admin console and the self-view `cove quota --team <name>` path.
            team (str):
            vms (list[TeamVm]):
    """

    next_cursor: None | str
    quota: TeamQuota
    team: str
    vms: list[TeamVm]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        next_cursor: None | str
        next_cursor = self.next_cursor

        quota = self.quota.to_dict()

        team = self.team

        vms = []
        for vms_item_data in self.vms:
            vms_item = vms_item_data.to_dict()
            vms.append(vms_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "next_cursor": next_cursor,
                "quota": quota,
                "team": team,
                "vms": vms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.team_quota import TeamQuota
        from ..models.team_vm import TeamVm

        d = dict(src_dict)

        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        quota = TeamQuota.from_dict(d.pop("quota"))

        team = d.pop("team")

        vms = []
        _vms = d.pop("vms")
        for vms_item_data in _vms:
            vms_item = TeamVm.from_dict(vms_item_data)

            vms.append(vms_item)

        team_vm_page = cls(
            next_cursor=next_cursor,
            quota=quota,
            team=team,
            vms=vms,
        )

        team_vm_page.additional_properties = d
        return team_vm_page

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
