# Copyright (c) 2026 VEXXHOST, Inc.
# SPDX-License-Identifier: Apache-2.0

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLES_DIR = REPO_ROOT / "roles"


def _iter_tasks(node):
    if isinstance(node, list):
        for item in node:
            yield from _iter_tasks(item)
    elif isinstance(node, dict):
        yield node
        for key in ("block", "rescue", "always"):
            if key in node:
                yield from _iter_tasks(node[key])


def test_helm_chart_repositories_are_oci_only():
    for defaults_path in sorted(ROLES_DIR.glob("*/defaults/*.yml")):
        data = yaml.safe_load(defaults_path.read_text()) or {}
        for key, value in data.items():
            if key.endswith("_helm_chart_repository"):
                assert isinstance(value, str) and value.startswith("oci://"), (
                    f"{defaults_path.relative_to(REPO_ROOT)}:{key} must use an "
                    f"oci:// Helm chart reference, got {value!r}"
                )


def test_helm_tasks_do_not_use_http_chart_repo_url():
    for tasks_path in sorted(ROLES_DIR.glob("*/tasks/*.yml")):
        tasks = yaml.safe_load(tasks_path.read_text()) or []
        for task in _iter_tasks(tasks):
            helm_args = task.get("kubernetes.core.helm")
            if isinstance(helm_args, dict):
                assert "chart_repo_url" not in helm_args, (
                    f"{tasks_path.relative_to(REPO_ROOT)} uses chart_repo_url; "
                    "Helm charts must be consumed as OCI artifacts (oci://...)"
                )
