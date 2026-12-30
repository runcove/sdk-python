"""The packages' publish workflows start on GitHub and hand their files on.

actions/upload-artifact leaves out a path whose last part starts with a dot, unless
`include-hidden-files` is set, and then the publish stops with "No files were found".
A public repository allows GitHub's own actions only. GitHub counts a `docker://` step as
an action too, and refuses the whole run before its first job: no job, no log.
"""

import pathlib
import re
from typing import Any

import pytest
from ruamel.yaml import YAML

PACKAGE = pathlib.Path(__file__).parents[1]
# Its neighbours are there only where all packages lie together.
NEIGHBOURS = [
    PACKAGE.parent.parent / name for name in ("sdk/typescript", "integrations/flue")
]
WORKFLOWS = [
    package / ".github/workflows/publish.yml"
    for package in (PACKAGE, *(n for n in NEIGHBOURS if n.is_dir()))
]


def _uploads(workflow: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        step["with"]
        for job in workflow["jobs"].values()
        for step in job["steps"]
        if step.get("uses", "").startswith("actions/upload-artifact@")
    ]


@pytest.mark.parametrize("path", WORKFLOWS, ids=lambda p: p.parts[-4])
def test_unit_publish_uploads_no_hidden_path(path: pathlib.Path) -> None:
    uploads = _uploads(YAML(typ="safe").load(path))
    assert uploads, f"{path} uploads nothing"
    for upload in uploads:
        if upload.get("include-hidden-files") is True:
            continue
        for line in str(upload["path"]).split():
            assert not pathlib.PurePosixPath(line).name.startswith("."), line


@pytest.mark.parametrize("path", WORKFLOWS, ids=lambda p: p.parts[-4])
def test_unit_publish_uses_only_githubs_own_actions(path: pathlib.Path) -> None:
    jobs = YAML(typ="safe").load(path)["jobs"].values()
    used = [job["uses"] for job in jobs if "uses" in job]
    used += [step["uses"] for job in jobs for step in job["steps"] if "uses" in step]
    assert used, f"{path} uses no action"
    assert [action for action in used if not action.startswith("actions/")] == []


def test_unit_pypi_upload_passes_every_input_on() -> None:
    jobs = YAML(typ="safe").load(WORKFLOWS[0])["jobs"]
    step = next(s for s in jobs["publish"]["steps"] if s["name"] == "Publish to PyPI")
    assert re.fullmatch(
        r"ghcr\.io/pypa/gh-action-pypi-publish@sha256:[0-9a-f]{64}",
        step["env"]["UPLOAD_IMAGE"],
    )
    passed = set(re.findall(r"--env (\w+)(?=\s)", step["run"]))
    assert {name for name in step["env"] if name != "UPLOAD_IMAGE"} <= passed
    assert {"ACTIONS_ID_TOKEN_REQUEST_URL", "ACTIONS_ID_TOKEN_REQUEST_TOKEN"} <= passed
