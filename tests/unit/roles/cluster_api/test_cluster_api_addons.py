# Copyright (c) 2026 VEXXHOST, Inc.
# SPDX-License-Identifier: Apache-2.0

import os
import re

import pytest
import yaml
from jinja2 import Environment

ROLE_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "..",
        "..",
        "..",
        "roles",
        "cluster_api",
    )
)


def _jinja_env():
    env = Environment()
    env.filters["regex_replace"] = lambda value, pattern, repl: re.sub(
        pattern, repl, str(value)
    )
    env.filters["bool"] = lambda value: bool(value)
    env.filters["combine"] = lambda a, b: {**a, **b}
    return env


def _load_yaml(rel_path):
    with open(os.path.join(ROLE_DIR, rel_path)) as f:
        return yaml.safe_load(f)


def test_bundled_addon_manifests_exist_and_parse():
    expected = {
        "addon-helm/v0.6.6": ["addon-components.yaml", "metadata.yaml"],
        "addon-cni/v0.1.1": [
            "addon-components.yaml",
            "metadata.yaml",
            "extensionconfig.yaml",
        ],
    }
    for subdir, filenames in expected.items():
        for filename in filenames:
            path = os.path.join(ROLE_DIR, "files", "providers", subdir, filename)
            assert os.path.isfile(path), f"Missing {path}"
            with open(path) as f:
                docs = [d for d in yaml.safe_load_all(f) if d is not None]
            assert docs, f"No YAML documents in {path}"


@pytest.mark.parametrize(
    "runtime_sdk,expected_env",
    [
        (False, {"CLUSTER_TOPOLOGY": "true", "EXP_CLUSTER_RESOURCE_SET": "true"}),
        (
            True,
            {
                "CLUSTER_TOPOLOGY": "true",
                "EXP_CLUSTER_RESOURCE_SET": "true",
                "EXP_RUNTIME_SDK": "true",
            },
        ),
    ],
)
def test_cluster_api_environment_runtime_sdk(runtime_sdk, expected_env):
    vars_data = _load_yaml("vars/main.yml")
    rendered = (
        _jinja_env()
        .from_string(vars_data["_cluster_api_environment"])
        .render(
            cluster_api_runtime_sdk=runtime_sdk,
            cluster_api_github_token="",
        )
    )
    assert yaml.safe_load(rendered) == expected_env


def test_cluster_api_providers_includes_helm_and_cni_addons():
    vars_data = _load_yaml("vars/main.yml")
    rendered = (
        _jinja_env()
        .from_string(vars_data["_cluster_api_providers"])
        .render(
            cluster_api_provider_path="/var/lib/cluster-api/providers",
            cluster_api_core_provider="cluster-api",
            cluster_api_core_version="1.13.2",
            cluster_api_bootstrap_provider="kubeadm",
            cluster_api_bootstrap_version="1.13.2",
            cluster_api_control_plane_provider="kubeadm",
            cluster_api_control_plane_version="1.13.2",
            cluster_api_infrastructure_provider="openstack",
            cluster_api_infrastructure_version="0.14.4",
            cluster_api_addon_providers=[
                {"name": "csr-approver", "version": "0.1.0"},
                {"name": "helm", "version": "0.6.6"},
                {"name": "cni", "version": "v0.1.1"},
            ],
        )
    )
    providers = yaml.safe_load(rendered)
    by_label = {p["label"]: p for p in providers}

    assert by_label["addon-helm"]["version"] == "0.6.6"
    assert by_label["addon-helm"]["url"] == (
        "/var/lib/cluster-api/providers/addon-helm/v0.6.6/addon-components.yaml"
    )
    assert by_label["addon-cni"]["version"] == "0.1.1"
    assert by_label["addon-cni"]["url"] == (
        "/var/lib/cluster-api/providers/addon-cni/v0.1.1/addon-components.yaml"
    )
    assert "extension_config" not in by_label["addon-cni"]


def test_cluster_api_providers_preserves_explicit_extension_config():
    vars_data = _load_yaml("vars/main.yml")
    rendered = (
        _jinja_env()
        .from_string(vars_data["_cluster_api_providers"])
        .render(
            cluster_api_provider_path="/var/lib/cluster-api/providers",
            cluster_api_core_provider="cluster-api",
            cluster_api_core_version="1.13.2",
            cluster_api_bootstrap_provider="kubeadm",
            cluster_api_bootstrap_version="1.13.2",
            cluster_api_control_plane_provider="kubeadm",
            cluster_api_control_plane_version="1.13.2",
            cluster_api_infrastructure_provider="openstack",
            cluster_api_infrastructure_version="0.14.4",
            cluster_api_addon_providers=[
                {"name": "cni", "version": "0.1.1", "extension_config": False},
                {
                    "name": "custom",
                    "version": "1.0.0",
                    "url": "https://example.com/addon-components.yaml",
                    "extension_config": "/etc/cluster-api/custom-ext.yaml",
                },
            ],
        )
    )
    providers = yaml.safe_load(rendered)
    by_label = {p["label"]: p for p in providers}

    assert by_label["addon-cni"]["extension_config"] is False
    assert (
        by_label["addon-custom"]["extension_config"]
        == "/etc/cluster-api/custom-ext.yaml"
    )


def test_explicit_extension_config_existence_is_asserted_before_apply():
    tasks = _load_yaml("tasks/patch.yml")
    by_name = {t["name"]: t for t in tasks}
    names = [t["name"] for t in tasks]
    assert names.index("Check for add-on ExtensionConfig manifests") < names.index(
        "Ensure configured add-on ExtensionConfig manifests exist"
    )
    assert names.index(
        "Ensure configured add-on ExtensionConfig manifests exist"
    ) < names.index("Apply add-on ExtensionConfig manifests")

    stat_task = by_name["Check for add-on ExtensionConfig manifests"]
    assert stat_task["ansible.builtin.stat"]["follow"] is True

    assert_task = by_name["Ensure configured add-on ExtensionConfig manifests exist"]
    assert_loop_tmpl = _jinja_env().from_string(assert_task["loop"])
    assert_that = [
        _jinja_env().from_string("{{ " + cond + " }}")
        for cond in assert_task["ansible.builtin.assert"]["that"]
    ]

    sample_results = [
        {
            "skipped": True,
            "item": {"name": "cni-disabled", "extension_config": False},
        },
        {
            "stat": {"exists": False},
            "item": {"name": "helm-auto"},
        },
        {
            "stat": {"exists": False},
            "item": {"name": "cni-none", "extension_config": None},
        },
        {
            "skipped": True,
            "item": {"name": "cni-int", "extension_config": 123},
        },
        {
            "skipped": True,
            "item": {"name": "cni-bool-true", "extension_config": True},
        },
        {
            "skipped": True,
            "item": {"name": "cni-list", "extension_config": ["/tmp/a.yaml"]},
        },
        {
            "stat": {"exists": True, "isreg": False},
            "item": {"name": "cni-dir", "extension_config": "/etc/cluster-api"},
        },
        {
            "stat": {"exists": False},
            "item": {"name": "cni-empty", "extension_config": ""},
        },
        {
            "stat": {"exists": False},
            "item": {"name": "cni-missing", "extension_config": "/missing.yaml"},
        },
        {
            "stat": {"exists": True, "isreg": True, "path": "/etc/ext.yaml"},
            "item": {"name": "cni-valid", "extension_config": "/etc/ext.yaml"},
        },
    ]
    selected = yaml.safe_load(
        assert_loop_tmpl.render(
            _cluster_api_addon_extension_configs={"results": sample_results}
        )
    )
    selected_names = [entry["item"]["name"] for entry in selected]
    assert selected_names == [
        "cni-int",
        "cni-bool-true",
        "cni-list",
        "cni-dir",
        "cni-empty",
        "cni-missing",
        "cni-valid",
    ]

    for entry in selected:
        all_ok = True
        for cond_tmpl in assert_that:
            if not yaml.safe_load(cond_tmpl.render(item=entry)):
                all_ok = False
                break
        if entry["item"]["name"] == "cni-valid":
            assert all_ok is True
        else:
            assert all_ok is False, f"Expected {entry['item']['name']} to fail assert"


@pytest.mark.parametrize(
    "feature_gates_arg,expected_patches",
    [
        (
            "--feature-gates=ClusterTopology=true,RuntimeSDK=false,PriorityQueue=true",
            [
                {
                    "namespace": "capi-system",
                    "name": "capi-controller-manager",
                    "path": "/spec/template/spec/containers/0/args/1",
                    "value": "--feature-gates=ClusterTopology=true,RuntimeSDK=true,PriorityQueue=true",
                }
            ],
        ),
        (
            "--feature-gates=ClusterTopology=true,RuntimeSDK=true,PriorityQueue=true",
            [],
        ),
        (
            "--feature-gates=ClusterTopology=true",
            [
                {
                    "namespace": "capi-system",
                    "name": "capi-controller-manager",
                    "path": "/spec/template/spec/containers/0/args/1",
                    "value": "--feature-gates=ClusterTopology=true,RuntimeSDK=true",
                }
            ],
        ),
    ],
)
def test_runtime_sdk_patch_computation(feature_gates_arg, expected_patches):
    tasks = _load_yaml("tasks/patch.yml")
    compute_task = next(
        t
        for t in tasks
        if t["name"]
        == "Compute RuntimeSDK feature gate patch for core Cluster API deployment"
    )
    expr = compute_task["ansible.builtin.set_fact"]["_cluster_api_runtime_sdk_patches"]
    deployments = {
        "resources": [
            {
                "metadata": {
                    "name": "capi-controller-manager",
                    "namespace": "capi-system",
                    "labels": {"cluster.x-k8s.io/provider": "cluster-api"},
                },
                "spec": {
                    "template": {
                        "spec": {
                            "containers": [
                                {
                                    "name": "manager",
                                    "args": ["--leader-elect", feature_gates_arg],
                                }
                            ]
                        }
                    }
                },
            },
            {
                "metadata": {
                    "name": "caaph-controller-manager",
                    "namespace": "caaph-system",
                    "labels": {"cluster.x-k8s.io/provider": "addon-helm"},
                },
                "spec": {
                    "template": {
                        "spec": {
                            "containers": [
                                {
                                    "name": "manager",
                                    "args": ["--leader-elect"],
                                }
                            ]
                        }
                    }
                },
            },
        ]
    }
    rendered = (
        _jinja_env()
        .from_string(expr)
        .render(
            _cluster_api_deployments=deployments,
            cluster_api_core_provider="cluster-api",
        )
    )
    assert yaml.safe_load(rendered) == expected_patches
