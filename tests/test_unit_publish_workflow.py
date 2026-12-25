"""The packages' publish workflows hand their files from one job to the next.

actions/upload-artifact leaves out a path whose last part starts with a dot, unless
`include-hidden-files` is set, and then the publish stops with "No files were found".
"""

import pathlib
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
