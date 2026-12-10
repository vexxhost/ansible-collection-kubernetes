# Copyright (c) 2026 VEXXHOST, Inc.
# SPDX-License-Identifier: Apache-2.0

import copy
from pathlib import Path

import pytest
import yaml
from ansible.errors import AnsibleFilterError
from ansible.plugins.filter.core import combine, to_bool
from ansible_collections.vexxhost.kubernetes.plugins.filter.kubeadm_cluster_args import (
    kubeadm_cluster_args,
)
from ansible_collections.vexxhost.kubernetes.plugins.filter.kubeadm_image_repository import (
    kubeadm_image_repository,
)
from jinja2.nativetypes import NativeEnvironment

ROOT = Path(__file__).resolve().parents[4]


@pytest.mark.parametrize("api", ["v1beta2", "v1beta3", "v1beta4"])
def test_replaces_owned_repositories_and_preserves_other_cluster_settings(api):
    stored = {
        "apiVersion": "kubeadm.k8s.io/" + api,
        "kind": "ClusterConfiguration",
        "imageRepository": "old.example/k8s",
        "dns": {
            "imageRepository": "old.example/dns",
            "imageTag": "custom",
            "disabled": True,
        },
        "networking": {"dnsDomain": "custom.internal"},
        "etcd": {"external": {"endpoints": ["https://db.example:2379"]}},
        "apiServer": {"certSANs": ["api.example"]},
    }
    original = copy.deepcopy(stored)
    result = kubeadm_image_repository(stored, "mirror.example:5000/k8s/")
    assert result["imageRepository"] == "mirror.example:5000/k8s"
    assert result["dns"] == {
        "imageRepository": "mirror.example:5000/k8s/coredns",
        "imageTag": "custom",
        "disabled": True,
    }
    for field in ["networking", "etcd", "apiServer", "apiVersion", "kind"]:
        assert result[field] == stored[field]
    assert stored == original
    assert kubeadm_image_repository(result, "mirror.example:5000/k8s") == result


@pytest.mark.parametrize("requested", ["registry.k8s.io", "k8s.gcr.io"])
def test_return_to_default_clears_old_mirror_without_deleting_dns_options(requested):
    result = kubeadm_image_repository(
        {
            "imageRepository": "old.example",
            "dns": {"imageRepository": "old.example/dns", "imageTag": "custom"},
        },
        requested,
    )
    assert result["imageRepository"] == "registry.k8s.io"
    assert result["dns"] == {"imageTag": "custom"}


def test_default_cluster_without_custom_dns_stays_idempotent():
    stored = {"imageRepository": "registry.k8s.io", "dns": {}}
    assert kubeadm_image_repository(stored, "registry.k8s.io") == stored


def test_older_kubeadm_defaults_can_be_selected_explicitly():
    result = kubeadm_image_repository({}, "registry.k8s.io", "k8s.gcr.io")
    assert result == {"imageRepository": "k8s.gcr.io"}


def test_ipv6_literal_and_mixed_case_dns_mirrors_are_accepted():
    ipv6 = kubeadm_image_repository({}, "[fd00::1]:5000/k8s/")
    assert ipv6 == {
        "imageRepository": "[fd00::1]:5000/k8s",
        "dns": {"imageRepository": "[fd00::1]:5000/k8s/coredns"},
    }
    mixed = kubeadm_image_repository({"dns": None}, "Registry.Example.com:5000/k8s")
    assert mixed == {
        "imageRepository": "Registry.Example.com:5000/k8s",
        "dns": {"imageRepository": "Registry.Example.com:5000/k8s/coredns"},
    }


@pytest.mark.parametrize(
    "repository",
    [
        "",
        "/",
        "/mirror.example/k8s",
        "mirror.example//k8s",
        "mirror..example/k8s",
        "[not-ipv6]:5000/k8s",
        "[fe80::1%eth0]:5000/k8s",
        "mirror.example:99999/k8s",
        "mirror.example:\u00b2/k8s",
        "mirror.example/K8S",
        "mirror.example:5000/k8s:v1",
        "mirror.example/k8s@sha256:0000",
        "https://mirror.example",
        "bad registry",
        None,
    ],
)
def test_invalid_repository_is_rejected_before_any_write(repository):
    with pytest.raises(AnsibleFilterError):
        kubeadm_image_repository({}, repository)


def test_invalid_stored_dns_shape_is_not_overwritten():
    with pytest.raises(AnsibleFilterError, match="DNS"):
        kubeadm_image_repository({"dns": "unexpected"}, "mirror.example")


def test_cluster_configuration_task_reconciles_image_repository():
    tasks = yaml.safe_load(
        (ROOT / "roles/kubernetes/tasks/cluster-configuration.yml").read_text()
    )
    update = next(
        task
        for task in tasks
        if task["name"]
        == "Update the component arguments in the stored kubeadm cluster configuration"
    )
    env = NativeEnvironment()
    env.filters.update(combine=combine, bool=to_bool)
    env.filters["vexxhost.kubernetes.kubeadm_cluster_args"] = kubeadm_cluster_args
    env.filters["vexxhost.kubernetes.kubeadm_image_repository"] = (
        kubeadm_image_repository
    )
    stored = {
        "apiVersion": "kubeadm.k8s.io/v1beta4",
        "kind": "ClusterConfiguration",
        "imageRepository": "old.example/k8s",
        "networking": {"podSubnet": "10.244.0.0/16"},
    }
    result = env.from_string(
        update["vars"]["kubernetes_kubeadm_cluster_configuration"]
    ).render(
        kubernetes_kubeadm_stored_cluster_configuration=stored,
        kubernetes_remove_kube_proxy=False,
        kubernetes_kubeadm_etcd_args={},
        kubernetes_kubeadm_api_server_args={},
        kubernetes_kubeadm_controller_manager_args={},
        kubernetes_kubeadm_scheduler_args={},
        kubernetes_image_repository="mirror.example/k8s/",
        kubernetes_kubeadm_default_image_repository="registry.k8s.io",
    )
    assert result["imageRepository"] == "mirror.example/k8s"
    assert result["dns"] == {"imageRepository": "mirror.example/k8s/coredns"}
    assert result["networking"] == stored["networking"]
