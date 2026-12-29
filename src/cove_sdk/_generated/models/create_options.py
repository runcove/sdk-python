from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_choice import CreateChoice
    from ..models.quota_choice import QuotaChoice


T = TypeVar("T", bound="CreateOptions")


@_attrs_define
class CreateOptions:
    """What the caller may choose for a new VM, and what each quota they may
    charge says to a VM of the size asked about.

    It reserves nothing and holds nothing: somebody else can take the last
    place before the create, and the create's own answer counts.

        Attributes:
            auto_pause (list[CreateChoice]): When the VM pauses. The first one, with an empty `id`, is the server's
                default for a new VM; the others are an idle time in seconds, or
                `always_on`.
            expiry (list[CreateChoice]): When the VM is deleted. The first one is the default.
            nested_virt (bool): Whether the caller may ask for nested virtualisation.
            quotas (list[QuotaChoice]): The caller's own quota first, then each team they may create a VM for,
                by name. It is the quota that is judged, over every server, never the
                free room on one: a VM that fits its quota can still find no server
                with room for it.
            registry_images (bool): Whether an image from a registry can be named; a Mac runs only the
                images it lists.
            waits (str): What a form says beside its waiting Create button when the choice is
                none of `quotas`: a link named a team the caller cannot charge. The
                server proposes no quota: a team pays only when the person picked it.
            no_room (None | str | Unset): What to tell the person when no quota has room; missing when one has.
            start_note (None | str | Unset): What there is to say about the start of a VM whatever its image is: on
                a Mac, how long it takes. Missing elsewhere.
    """

    auto_pause: list[CreateChoice]
    expiry: list[CreateChoice]
    nested_virt: bool
    quotas: list[QuotaChoice]
    registry_images: bool
    waits: str
    no_room: None | str | Unset = UNSET
    start_note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        auto_pause = []
        for auto_pause_item_data in self.auto_pause:
            auto_pause_item = auto_pause_item_data.to_dict()
            auto_pause.append(auto_pause_item)

        expiry = []
        for expiry_item_data in self.expiry:
            expiry_item = expiry_item_data.to_dict()
            expiry.append(expiry_item)

        nested_virt = self.nested_virt

        quotas = []
        for quotas_item_data in self.quotas:
            quotas_item = quotas_item_data.to_dict()
            quotas.append(quotas_item)

        registry_images = self.registry_images

        waits = self.waits

        no_room: None | str | Unset
        if isinstance(self.no_room, Unset):
            no_room = UNSET
        else:
            no_room = self.no_room

        start_note: None | str | Unset
        if isinstance(self.start_note, Unset):
            start_note = UNSET
        else:
            start_note = self.start_note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "auto_pause": auto_pause,
                "expiry": expiry,
                "nested_virt": nested_virt,
                "quotas": quotas,
                "registry_images": registry_images,
                "waits": waits,
            }
        )
        if no_room is not UNSET:
            field_dict["no_room"] = no_room
        if start_note is not UNSET:
            field_dict["start_note"] = start_note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_choice import CreateChoice
        from ..models.quota_choice import QuotaChoice

        d = dict(src_dict)
        auto_pause = []
        _auto_pause = d.pop("auto_pause")
        for auto_pause_item_data in _auto_pause:
            auto_pause_item = CreateChoice.from_dict(auto_pause_item_data)

            auto_pause.append(auto_pause_item)

        expiry = []
        _expiry = d.pop("expiry")
        for expiry_item_data in _expiry:
            expiry_item = CreateChoice.from_dict(expiry_item_data)

            expiry.append(expiry_item)

        nested_virt = d.pop("nested_virt")

        quotas = []
        _quotas = d.pop("quotas")
        for quotas_item_data in _quotas:
            quotas_item = QuotaChoice.from_dict(quotas_item_data)

            quotas.append(quotas_item)

        registry_images = d.pop("registry_images")

        waits = d.pop("waits")

        def _parse_no_room(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        no_room = _parse_no_room(d.pop("no_room", UNSET))

        def _parse_start_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_note = _parse_start_note(d.pop("start_note", UNSET))

        create_options = cls(
            auto_pause=auto_pause,
            expiry=expiry,
            nested_virt=nested_virt,
            quotas=quotas,
            registry_images=registry_images,
            waits=waits,
            no_room=no_room,
            start_note=start_note,
        )

        create_options.additional_properties = d
        return create_options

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
