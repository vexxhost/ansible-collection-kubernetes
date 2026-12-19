# Copyright (c) 2026 VEXXHOST, Inc.
# SPDX-License-Identifier: Apache-2.0

import json
import os
import re

import pytest
import yaml
from ansible.plugins.filter.core import combine, to_bool
from ansible_collections.vexxhost.kubernetes.plugins.filter.docker_image import (
    docker_image,
)
from jinja2.nativetypes import NativeEnvironment

REPO_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..", "..")
)
ROLE_DIR = os.path.join(REPO_ROOT, "roles", "metrics_server")


def _load_yaml(path):
    with open(path) as f:
        return yaml.safe_load(f)


def _jinja_env():
    env = NativeEnvironment()
    env.filters["bool"] = to_bool
    env.filters["combine"] = combine
    env.filters["vexxhost.kubernetes.docker_image"] = docker_image
    return env


def _render_value(env, value, context):
    if isinstance(value, str) and "{{" in value:
        return env.from_string(value).render(**context)
    if isinstance(value, dict):
        return {k: _render_value(env, v, context) for k, v in value.items()}
    if isinstance(value, list):
        return [_render_value(env, item, context) for item in value]
    return value


def _render_role_vars(overrides=None):
    defaults = _load_yaml(os.path.join(ROLE_DIR, "defaults", "main.yml"))
    role_vars = _load_yaml(os.path.join(ROLE_DIR, "vars", "main.yml"))
    tasks = _load_yaml(os.path.join(ROLE_DIR, "tasks", "main.yml"))

    raw = dict(defaults)
    if overrides:
        raw.update(overrides)
    raw.update(role_vars)
    raw["omit"] = "__omit_place_holder__"

    env = _jinja_env()
    resolved = {}
    for key, value in raw.items():
        resolved[key] = _render_value(env, value, {**raw, **resolved})

    helm_task = tasks[0]["kubernetes.core.helm"]
    resolved_task = _render_value(env, helm_task, resolved)
    return resolved, resolved_task


def test_default_helm_values_and_oci_repository():
    _, task = _render_role_vars()

    assert task["name"] == "metrics-server"
    assert task["chart_ref"] == "oci://ghcr.io/vexxhost/charts/metrics-server"
    assert "chart_repo_url" not in task
    assert task["chart_version"] == "3.14.0"
    assert task["release_namespace"] == "kube-system"
    assert task["values"] == {
        "image": {
            "repository": "registry.k8s.io/metrics-server/metrics-server",
            "tag": "v0.9.2",
        },
        "args": ["--kubelet-insecure-tls"],
        "nodeSelector": {},
    }


def test_oci_chart_repository_override():
    _, task = _render_role_vars(
        {
            "metrics_server_helm_chart_repository": "oci://registry.example.com/charts/metrics-server",
            "metrics_server_helm_chart_version": "3.15.0",
        }
    )

    assert task["chart_ref"] == "oci://registry.example.com/charts/metrics-server"
    assert "chart_repo_url" not in task
    assert task["chart_version"] == "3.15.0"


def test_image_with_digest_preserves_digest_in_tag():
    digest = "sha256:" + "a" * 64
    _, task = _render_role_vars(
        {
            "metrics_server_image": f"ghcr.io/vexxhost/metrics-server:v0.9.2@{digest}",
        }
    )

    assert task["values"]["image"] == {
        "repository": "ghcr.io/vexxhost/metrics-server",
        "tag": f"v0.9.2@{digest}",
    }


def test_kubelet_tls_and_extra_args_and_helm_values_override():
    _, task = _render_role_vars(
        {
            "metrics_server_kubelet_insecure_tls": False,
            "metrics_server_extra_args": ["--metric-resolution=30s"],
            "metrics_server_node_selector": {"openstack-control-plane": "enabled"},
            "metrics_server_helm_values": {
                "replicas": 2,
                "podDisruptionBudget": {"enabled": True, "minAvailable": 1},
            },
        }
    )

    assert task["values"]["args"] == ["--metric-resolution=30s"]
    assert task["values"]["nodeSelector"] == {"openstack-control-plane": "enabled"}
    assert task["values"]["replicas"] == 2
    assert task["values"]["podDisruptionBudget"] == {
        "enabled": True,
        "minAvailable": 1,
    }


def test_site_playbook_gates_metrics_server_as_opt_in():
    site = _load_yaml(os.path.join(REPO_ROOT, "playbooks", "site.yml"))
    control_plane_play = site[-1]
    ms_roles = [
        r
        for r in control_plane_play["roles"]
        if isinstance(r, dict) and r.get("role") == "metrics_server"
    ]
    assert len(ms_roles) == 1
    when_expr = ms_roles[0]["when"]

    env = _jinja_env()
    assert env.from_string(f"{{{{ {when_expr} }}}}").render() is False
    assert (
        env.from_string(f"{{{{ {when_expr} }}}}").render(metrics_server_enabled=False)
        is False
    )
    assert (
        env.from_string(f"{{{{ {when_expr} }}}}").render(metrics_server_enabled=True)
        is True
    )


def test_renovate_custom_managers_match_defaults():
    with open(os.path.join(REPO_ROOT, "renovate.json")) as f:
        renovate = json.load(f)
    with open(os.path.join(ROLE_DIR, "defaults", "main.yml")) as f:
        defaults_text = f.read()
    defaults = yaml.safe_load(defaults_text)

    managers = renovate["customManagers"]
    matched = {}
    for manager in managers:
        for pattern in manager["matchStrings"]:
            # Convert JS named groups (?<name>...) to Python (?P<name>...)
            py_pattern = re.sub(r"\(\?<([^>]+)>", r"(?P<\1>", pattern)
            m = re.search(py_pattern, defaults_text)
            assert m is not None, f"Renovate regex did not match defaults: {pattern}"
            matched[manager["depNameTemplate"]] = m.group("currentValue")

    assert (
        matched["ghcr.io/vexxhost/charts/metrics-server"]
        == defaults["metrics_server_helm_chart_version"]
    )
    assert (
        matched["registry.k8s.io/metrics-server/metrics-server"]
        == defaults["metrics_server_image_tag"]
    )


@pytest.mark.parametrize(
    "resources,expected",
    [
        ([{"status": {}}], False),
        (
            [
                {
                    "status": {
                        "phase": "Running",
                        "conditions": [{"type": "Ready", "status": "False"}],
                    }
                }
            ],
            False,
        ),
        (
            [
                {
                    "status": {
                        "phase": "Running",
                        "conditions": [{"type": "Ready", "status": "True"}],
                    }
                }
            ],
            True,
        ),
    ],
)
def test_molecule_verify_pod_ready_expression(resources, expected):
    verify = _load_yaml(
        os.path.join(
            REPO_ROOT, "extensions", "molecule", "metrics-server", "verify.yml"
        )
    )
    wait_task = next(
        t
        for t in verify[0]["tasks"]
        if t["name"] == "Wait for metrics-server pods to be ready"
    )
    ready_expr = wait_task["until"][1]
    env = _jinja_env()
    assert (
        env.from_string(f"{{{{ {ready_expr} }}}}").render(
            _ms_pods={"resources": resources}
        )
        is expected
    )


@pytest.mark.parametrize(
    "hpa_status,expected",
    [
        ({}, False),
        ({"currentMetrics": None, "conditions": None}, False),
        (
            {
                "currentMetrics": [{"type": "Resource"}],
                "conditions": [{"type": "ScalingActive", "status": "False"}],
            },
            False,
        ),
        (
            {
                "currentMetrics": [{"type": "Resource"}],
                "conditions": [{"type": "ScalingActive", "status": "True"}],
            },
            True,
        ),
    ],
)
def test_molecule_verify_hpa_ready_expressions(hpa_status, expected):
    verify = _load_yaml(
        os.path.join(
            REPO_ROOT, "extensions", "molecule", "metrics-server", "verify.yml"
        )
    )
    wait_task = next(
        t
        for t in verify[0]["tasks"]
        if t["name"] == "Wait for HorizontalPodAutoscaler to evaluate CPU metrics"
    )
    env = _jinja_env()
    context = {"_ms_hpa": {"resources": [{"status": hpa_status}]}}
    result = all(
        env.from_string(f"{{{{ {expr} }}}}").render(**context)
        for expr in wait_task["until"]
    )
    assert result is expected
