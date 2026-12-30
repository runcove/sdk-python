from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.audit_facet_column import AuditFacetColumn
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_facet_value import AuditFacetValue


T = TypeVar("T", bound="AuditFacets")


@_attrs_define
class AuditFacets:
    """A column's values, most rows first (then by value), at most
    [`MAX_FACET_VALUES`], and every event kind the server names.

        Attributes:
            column (AuditFacetColumn): A column whose values can be counted.
            values (list[AuditFacetValue]):
            matching (int | Unset): How many rows the list shows under all the filters, the column's own
                included; at most [`AUDIT_FACET_MAX_ROWS`] (the newest rows are
                counted). `rows_capped` is judged without the column's own filter, so
                a capped read can still show fewer than that here.
            rows_capped (bool | Unset): The values' counts are over the newest [`AUDIT_FACET_MAX_ROWS`] rows
                that match every filter but the column's own; older rows are not counted.
            truncated (bool | Unset): More values existed than were returned.
    """

    column: AuditFacetColumn
    values: list[AuditFacetValue]
    matching: int | Unset = UNSET
    rows_capped: bool | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        column = self.column.value

        values = []
        for values_item_data in self.values:
            values_item = values_item_data.to_dict()
            values.append(values_item)

        matching = self.matching

        rows_capped = self.rows_capped

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "column": column,
                "values": values,
            }
        )
        if matching is not UNSET:
            field_dict["matching"] = matching
        if rows_capped is not UNSET:
            field_dict["rows_capped"] = rows_capped
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.audit_facet_value import AuditFacetValue

        d = dict(src_dict)
        column = AuditFacetColumn(d.pop("column"))

        values = []
        _values = d.pop("values")
        for values_item_data in _values:
            values_item = AuditFacetValue.from_dict(values_item_data)

            values.append(values_item)

        matching = d.pop("matching", UNSET)

        rows_capped = d.pop("rows_capped", UNSET)

        truncated = d.pop("truncated", UNSET)

        audit_facets = cls(
            column=column,
            values=values,
            matching=matching,
            rows_capped=rows_capped,
            truncated=truncated,
        )

        audit_facets.additional_properties = d
        return audit_facets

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
