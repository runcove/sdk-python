"""Contract operations in the coverage set that no ergonomic method wraps yet.

The coverage set is every operation whose ``x-listeners`` contains ``external`` (the TypeScript
SDK's Q3a predicate); ``tests/test_unit_coverage.py`` holds the clients to it. Both clients wrap
every one of them except the operations named below, each with a comment naming the work that will
wrap it: an operation added to the contract fails the coverage test until a method wraps it or it is
named here.
"""

NOT_YET_WRAPPED: frozenset[str] = frozenset(
    {
        "listMyConnectedApps",
        # Whether what a person needs of Cove works: made for the Status page. A method in both clients is a pull
        # request of its own.
        "getMyStatus",
        # The shell and CLI `team admin add|rm` shipped without these two: each needs a method in both clients,
        # generated types and tests, which is a pull request of its own.
        "deleteTeamAdmin",
        "putTeamAdmin",
        # Setting a team member's role (the viewer role) is served before Teams is switched on (`[web] teams_enabled`,
        # off by default): the method that wraps it, in both clients, comes with the Teams piece.
        "putTeamMember",
        # A team's activity listing is served before Teams is switched on, like the role above: the method that
        # wraps it, in both clients, comes with the Teams piece.
        "listTeamActivity",
        # The trust-policy and VM self-token operations are served on the bearer listener but not yet wrapped by
        # the SDK: each needs a method in both clients, generated types and tests, which is a pull request of its own.
        "deleteTrustPolicy",
        # Moving a VM to another host is not for production yet: the methods that wrap it, in both clients, come
        # when it is.
        "cancelVmMove",
        "listVmMoves",
        "moveVm",
        "getVmSelfToken",
        # The force stop: the method that wraps it, in both clients, comes in a pull request of its own.
        "forceStopVm",
        # The VM desktop operations are in the contract before anything answers them (they refuse with
        # `desktop_not_supported`): the methods that wrap them come with the piece that builds the desktop.
        "getVmDesktop",
        "listTrustPolicies",
        "putTrustPolicy",
        "setVmDesktop",
        "setVmSelfToken",
        "testTrustPolicy",
    }
)
