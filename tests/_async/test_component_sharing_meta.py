"""VM sharing, meta.users() and meta.openapi() round-trips (mirrored to the sync client by unasync)."""

import pytest
from mockapi import Api

from cove_sdk._async._transport import AsyncCoveTransport
from cove_sdk._async.resources.meta import Meta
from cove_sdk._async.resources.vms import Vms
from cove_sdk._generated.models import (
    CreateOptions,
    GrantShareOutcome,
    OwnerAcceptDto,
    OwnerOfferDetailDto,
    OwnerOfferDto,
    QuotaHistory,
    RevokeShareOutcome,
    SharedVmSummary,
    ShareEntry,
)
from cove_sdk.auth import BearerAuth
from cove_sdk.errors import CoveError

SHARE = {
    "granted_at": "2026-10-01T00:00:00Z",
    "granted_by": "alice",
    "role": "collaborator",
    "subject_id": "eng",
    "subject_type": "team",
}


OFFER = {
    "vm": "a b",
    "team": "platform",
    "from": "alice",
    "to": "bob",
    "offered_by": "alice",
    "offered_at": "2026-12-15T10:00:00Z",
    "expires_at": "2026-12-22T10:00:00Z",
    "notice": "Anything already copied out of the VM is not recalled; rotate what matters.",
}
HOLDERS = [
    {"name": "alice", "kind": "previous_owner", "role": "admin"},
    {"name": "platform", "kind": "team_share", "role": "user"},
]


def _t(api: Api) -> AsyncCoveTransport:
    return AsyncCoveTransport(
        "https://h", auth=BearerAuth("cvk_t"), transport=api.transport()
    )


async def test_component_vms_sharing_round_trips() -> None:
    api = (
        Api()
        .on(
            "GET",
            "/api/vms/shared-with-me",
            (
                200,
                [
                    {
                        "image": "fedora-43",
                        "name": "w",
                        "owner": "bob",
                        "state": "running",
                    }
                ],
            ),
        )
        .on("GET", "/api/vms/v/access", (200, [SHARE]))
        .on("POST", "/api/vms/v/access", (201, {"user_known": False}))
        .on("DELETE", "/api/vms/v/access/team/eng", (200, {"revoked": True}))
    )
    vms = Vms(_t(api))
    shared = await vms.shared_with_me()
    assert isinstance(shared[0], SharedVmSummary)
    assert (shared[0].name, shared[0].owner) == ("w", "bob")
    access = await vms.access("v")
    assert isinstance(access[0], ShareEntry) and access[0].subject_id == "eng"
    granted = await vms.share(
        "v", subject_type="team", subject_id="eng", role="collaborator"
    )
    assert (api.last.method, api.last_json()) == (
        "POST",
        {"subject_type": "team", "subject_id": "eng", "role": "collaborator"},
    )
    assert isinstance(granted, GrantShareOutcome) and granted.user_known is False
    revoked = await vms.unshare("v", "team", "eng")
    assert (api.last.method, api.last.url.path) == (
        "DELETE",
        "/api/vms/v/access/team/eng",
    )
    assert isinstance(revoked, RevokeShareOutcome) and revoked.revoked is True


async def test_component_vms_unshare_guards_all_three_segments() -> None:
    api = Api()
    vms = Vms(_t(api))
    for args in (("..", "user", "bob"), ("v", ".", "bob"), ("v", "user", "..")):
        with pytest.raises(CoveError):
            await vms.unshare(*args)
    with pytest.raises(CoveError):
        await vms.access("..")
    with pytest.raises(CoveError):
        await vms.share("", subject_type="user", subject_id="bob", role="user")
    assert api.seen == []


async def test_component_vms_unshare_encodes_each_segment() -> None:
    api = Api().on("DELETE", "/api/vms/v/access/user/a%2Fb", (200, {"revoked": False}))
    out = await Vms(_t(api)).unshare("v", "user", "a/b")
    assert out.revoked is False


async def test_component_vms_offer_owner_puts_the_recipient() -> None:
    api = Api().on("PUT", "/api/vms/a%20b/owner-offer", (200, OFFER))
    out = await Vms(_t(api)).offer_owner("a b", recipient="bob")
    assert (api.last.method, api.last.url.raw_path) == (
        "PUT",
        b"/api/vms/a%20b/owner-offer",
    )
    assert api.last_json() == {"recipient": "bob"}
    assert isinstance(out, OwnerOfferDto)
    assert (out.vm, out.team, out.from_, out.to, out.offered_by) == (
        "a b",
        "platform",
        "alice",
        "bob",
        "alice",
    )
    assert out.expires_at == "2026-12-22T10:00:00Z" and "rotate" in out.notice


async def test_component_vms_get_owner_offer_decodes_the_detail() -> None:
    api = Api().on(
        "GET",
        "/api/vms/a%20b/owner-offer",
        (200, {"offer": OFFER, "who_keeps_access": HOLDERS}),
    )
    out = await Vms(_t(api)).get_owner_offer("a b")
    assert (api.last.method, api.last.url.raw_path) == (
        "GET",
        b"/api/vms/a%20b/owner-offer",
    )
    assert api.last.content == b""
    assert isinstance(out, OwnerOfferDetailDto)
    assert isinstance(out.offer, OwnerOfferDto) and out.offer.to == "bob"
    assert [(h.name, h.kind, h.role) for h in out.who_keeps_access] == [
        ("alice", "previous_owner", "admin"),
        ("platform", "team_share", "user"),
    ]


async def test_component_vms_withdraw_owner_offer_deletes_and_returns_none() -> None:
    api = Api().on("DELETE", "/api/vms/a%20b/owner-offer", 204)
    assert await Vms(_t(api)).withdraw_owner_offer("a b") is None
    assert (api.last.method, api.last.url.raw_path) == (
        "DELETE",
        b"/api/vms/a%20b/owner-offer",
    )
    assert api.last.content == b""


async def test_component_vms_accept_owner_offer_decodes_the_outcome() -> None:
    api = Api().on(
        "POST",
        "/api/vms/a%20b/owner-offer/accept",
        (
            200,
            {
                "vm": "a b",
                "previous_owner": "alice",
                "new_owner": "bob",
                "who_keeps_access": HOLDERS,
                "secrets_redelivery": "delivered",
            },
        ),
    )
    out = await Vms(_t(api)).accept_owner_offer("a b")
    assert (api.last.method, api.last.url.raw_path) == (
        "POST",
        b"/api/vms/a%20b/owner-offer/accept",
    )
    assert api.last.content == b""
    assert isinstance(out, OwnerAcceptDto)
    assert (out.previous_owner, out.new_owner, out.secrets_redelivery) == (
        "alice",
        "bob",
        "delivered",
    )
    assert [h.name for h in out.who_keeps_access] == ["alice", "platform"]


async def test_component_vms_owner_offer_refuses_a_bad_name_before_sending() -> None:
    api = Api()
    vms = Vms(_t(api))
    for call in (
        lambda: vms.offer_owner("..", recipient="bob"),
        lambda: vms.get_owner_offer(""),
        lambda: vms.withdraw_owner_offer(".."),
        lambda: vms.accept_owner_offer(""),
    ):
        with pytest.raises(CoveError, match="path segment"):
            await call()
    assert api.seen == []


async def test_component_meta_create_options_ask_for_the_size_given() -> None:
    card = {"team": "", "title": "Your own quota", "left": "VMs 2 left", "full": False, "flag": ""}
    body = {
        "quotas": [{**card, "refused": "No room."}],
        "waits": "Choose a quota first.",
        "expiry": [],
        "auto_pause": [],
        "registry_images": True,
        "nested_virt": False,
    }
    api = Api().on("GET", "/api/me/create-options", (200, body))
    meta = Meta(_t(api))
    options = await meta.create_options(image="debian", memory_mb=2048)
    assert isinstance(options, CreateOptions) and options.quotas[0].refused == "No room."
    assert dict(api.seen[0].url.params) == {"image": "debian", "memory_mb": "2048"}
    await meta.create_options()
    assert dict(api.seen[1].url.params) == {}


async def test_component_meta_quota_history_sends_the_quota_and_window() -> None:
    day = {
        "day": "2026-12-18",
        "ram_mb_peak": 512,
        "disk_gb_peak": 20,
        "ram_mb_limit": 8192,
        "disk_gb_limit": 100,
    }
    body = {
        "scope": "team",
        "id": "t1",
        "days": 90,
        "history_since": "2026-12-01",
        "daily": [day],
        "limit_changes": [],
    }
    api = Api().on("GET", "/api/quotas/history", (200, body))
    meta = Meta(_t(api))
    history = await meta.quota_history("team", "t1", days=90)
    assert isinstance(history, QuotaHistory) and history.daily[0].ram_mb_peak == 512
    assert dict(api.seen[0].url.params) == {"scope": "team", "id": "t1", "days": "90"}
    # Without days none is sent, so the server's default window applies.
    await meta.quota_history("user", "alice")
    assert dict(api.seen[1].url.params) == {"scope": "user", "id": "alice"}


async def test_component_meta_users_and_openapi() -> None:
    doc = {
        "openapi": "3.1.0",
        "info": {"title": "cove", "version": "5"},
        "paths": {"/api/vms": {"get": {"operationId": "listVms"}}},
    }
    api = (
        Api()
        .on("GET", "/api/users", (200, ["alice", "bob"]))
        .on("GET", "/api/openapi.json", (200, doc))
    )
    meta = Meta(_t(api))
    assert await meta.users() == ["alice", "bob"]
    got = await meta.openapi()
    assert type(got) is dict
    assert got == doc
    assert got["paths"]["/api/vms"]["get"]["operationId"] == "listVms"
