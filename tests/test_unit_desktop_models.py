"""The desktop status object: the generated model reads and writes every value of every enum.

A released value set cannot grow (the generated parser raises on a value it does not know), so
each value the contract lists must parse, and write back as it came.
"""

import itertools

import pytest

from cove_sdk.types import (
    DesktopControl,
    DesktopFailure,
    DesktopState,
    ErrorCode,
    VmDesktop,
)


def test_unit_desktop_enums_hold_exactly_the_contract_values() -> None:
    assert {m.value for m in DesktopState} == {"off", "starting", "on", "stopping", "failed"}
    assert {m.value for m in DesktopControl} == {"none", "person", "returning"}
    assert {m.value for m in DesktopFailure} == {
        "start_failed",
        "stop_failed",
        "timed_out",
        "vm_unreachable",
        "viewer_failed",
        "internal",
    }
    assert ErrorCode("desktop_not_supported") is ErrorCode.DESKTOP_NOT_SUPPORTED


@pytest.mark.parametrize(
    ("state", "control"),
    list(itertools.product(DesktopState, DesktopControl)),
)
def test_unit_desktop_status_round_trips_every_state_and_control(
    state: DesktopState, control: DesktopControl
) -> None:
    body = {"state": state.value, "control": control.value, "needs_a_person": False}
    status = VmDesktop.from_dict(body)
    assert status.state is state
    assert status.control is control
    assert status.to_dict() == body


@pytest.mark.parametrize("failure", list(DesktopFailure))
def test_unit_desktop_status_round_trips_every_failure(failure: DesktopFailure) -> None:
    body = {
        "state": "failed",
        "failure": failure.value,
        "control": "none",
        "needs_a_person": True,
        "needs_a_person_since": "2026-12-14T00:00:00+00:00",
        "link": "https://vm.example.invalid",
    }
    status = VmDesktop.from_dict(body)
    assert status.failure is failure
    assert status.to_dict() == body


def test_unit_desktop_status_refuses_a_value_outside_the_set() -> None:
    with pytest.raises(ValueError):
        VmDesktop.from_dict({"state": "paused", "control": "none", "needs_a_person": False})
