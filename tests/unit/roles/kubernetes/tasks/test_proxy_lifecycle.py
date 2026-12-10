# Copyright (c) 2026 VEXXHOST, Inc.
# SPDX-License-Identifier: Apache-2.0

from pathlib import Path

import pytest
import yaml
from ansible.plugins.filter.core import combine, to_bool
from ansible_collections.vexxhost.kubernetes.plugins.filter.kubeadm_cluster_args import (
    kubeadm_cluster_args,
)
from ansible_collections.vexxhost.kubernetes.plugins.filter.kubeadm_image_repository import (
    kubeadm_image_repository,
)
from jinja2.nativetypes import NativeEnvironment

ROOT = Path(__file__).resolve().parents[5]


def _load_cluster_config_tasks():
    return yaml.safe_load(
        (ROOT / "roles/kubernetes/tasks/cluster-configuration.yml").read_text()
    )


@pytest.mark.parametrize("proxy", [None, {}, {"disabled": False}, {"disabled": True}])
def test_existing_proxy_intent_is_enforced_without_replacing_other_fields(proxy):
    tasks = _load_cluster_config_tasks()
    task = next(
        t for t in tasks if t["name"].startswith("Update the component arguments")
    )
    env = NativeEnvironment()
    env.filters.update(combine=combine, bool=to_bool)
    env.filters["vexxhost.kubernetes.kubeadm_cluster_args"] = kubeadm_cluster_args
    env.filters["vexxhost.kubernetes.kubeadm_image_repository"] = (
        kubeadm_image_repository
    )
    original = {
        "apiVersion": "kubeadm.k8s.io/v1beta4",
        "kind": "ClusterConfiguration",
        "networking": {"dnsDomain": "custom.internal"},
    }
    if proxy is not None:
        original["proxy"] = proxy
    result = env.from_string(
        task["vars"]["kubernetes_kubeadm_cluster_configuration"]
    ).render(
        kubernetes_kubeadm_stored_cluster_configuration=original,
        kubernetes_remove_kube_proxy=True,
        kubernetes_kubeadm_etcd_args={},
        kubernetes_kubeadm_api_server_args={},
        kubernetes_kubeadm_controller_manager_args={},
        kubernetes_kubeadm_scheduler_args={},
        kubernetes_image_repository="registry.k8s.io",
        kubernetes_kubeadm_default_image_repository="registry.k8s.io",
    )
    assert result["proxy"] == {"disabled": True}
    assert result["networking"] == original["networking"]


def test_migration_block_uses_immutable_flag_and_local_target_kubeadm():
    tasks = _load_cluster_config_tasks()
    migrate = next(
        t
        for t in tasks
        if t["name"] == "Migrate the stored configuration schema when required"
    )
    assert migrate["when"] == "kubernetes_kubeadm_config_migration_required | bool"
    assert "delegate_to" not in migrate
    write_old = next(
        t
        for t in migrate["block"]
        if t["name"] == "Write the original configuration for kubeadm migration"
    )
    assert (
        write_old["vars"]["kubernetes_kubeadm_migration_init"]["kind"]
        == "InitConfiguration"
    )
    assert (
        "criSocket"
        in write_old["vars"]["kubernetes_kubeadm_migration_init"]["nodeRegistration"]
    )
    readback = next(
        t for t in tasks if t["name"] == "Require persisted kubeadm proxy disabling"
    )
    assert "kubernetes_kubeadm_api_version == 'v1beta4'" in readback["when"]
