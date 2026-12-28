from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.proxy_port_info import ProxyPortInfo


T = TypeVar("T", bound="ProxyUrlInfo")


@_attrs_define
class ProxyUrlInfo:
    """GET /vms/{name}/url response body. See the note on `ProxyPortInfo` above —
    same ONE-gets-`ToSchema` rule applies to `ProxyUrlInfo` / `ProxyInvite`.

        Attributes:
            ports (list[ProxyPortInfo]):
            ssh_url (str): The VM's SSH address through the bastion, `ssh://<user>@<host>:<port>/<vm>`.
                `<user>` is the person who asks, percent-encoded. For the key of a team, a
                service or an administrator it is the VM's owner if the key's lists name
                them, else `user`. Empty when the server has no bastion (a Mac cove built
                without the embedded Warpgate).
            vm_name (str):
            desktop_url (None | str | Unset): The address of the VM's desktop (`https://<vm>-desktop.<base>/`), present
                only while the VM has a desktop address. Sign-in only: it is never
                public and has no invite, so it is not one of `ports`.
            web_url (None | str | Unset): The address Cove's web app is served on, as the server is configured
                (`[daemon.cli_releases] public_url`, else `https://<api_external_host>`):
                the VM's page is `<web_url>/vms/<vm_name>`. Absent when neither is
                configured.
    """

    ports: list[ProxyPortInfo]
    ssh_url: str
    vm_name: str
    desktop_url: None | str | Unset = UNSET
    web_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ports = []
        for ports_item_data in self.ports:
            ports_item = ports_item_data.to_dict()
            ports.append(ports_item)

        ssh_url = self.ssh_url

        vm_name = self.vm_name

        desktop_url: None | str | Unset
        if isinstance(self.desktop_url, Unset):
            desktop_url = UNSET
        else:
            desktop_url = self.desktop_url

        web_url: None | str | Unset
        if isinstance(self.web_url, Unset):
            web_url = UNSET
        else:
            web_url = self.web_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ports": ports,
                "ssh_url": ssh_url,
                "vm_name": vm_name,
            }
        )
        if desktop_url is not UNSET:
            field_dict["desktop_url"] = desktop_url
        if web_url is not UNSET:
            field_dict["web_url"] = web_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.proxy_port_info import ProxyPortInfo

        d = dict(src_dict)
        ports = []
        _ports = d.pop("ports")
        for ports_item_data in _ports:
            ports_item = ProxyPortInfo.from_dict(ports_item_data)

            ports.append(ports_item)

        ssh_url = d.pop("ssh_url")

        vm_name = d.pop("vm_name")

        def _parse_desktop_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        desktop_url = _parse_desktop_url(d.pop("desktop_url", UNSET))

        def _parse_web_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        web_url = _parse_web_url(d.pop("web_url", UNSET))

        proxy_url_info = cls(
            ports=ports,
            ssh_url=ssh_url,
            vm_name=vm_name,
            desktop_url=desktop_url,
            web_url=web_url,
        )

        proxy_url_info.additional_properties = d
        return proxy_url_info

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
