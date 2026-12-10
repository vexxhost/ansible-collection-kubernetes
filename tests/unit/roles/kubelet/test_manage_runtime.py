# Copyright (c) 2026 VEXXHOST, Inc.
# SPDX-License-Identifier: Apache-2.0

"""Tests for kubelet_manage_runtime dynamic runtime role inclusion."""

import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[4]


def _ansible_playbook():
    candidate = Path(sys.executable).with_name("ansible-playbook")
    if candidate.exists():
        return str(candidate)
    return shutil.which("ansible-playbook") or "ansible-playbook"


def test_kubelet_runtime_roles_are_included_dynamically():
    meta = yaml.safe_load((ROOT / "roles/kubelet/meta/main.yml").read_text())
    dep_roles = [
        dep["role"] if isinstance(dep, dict) else dep
        for dep in meta.get("dependencies", [])
    ]
    for runtime_role in (
        "vexxhost.containers.containerd",
        "vexxhost.containers.cri_tools",
        "vexxhost.containers.cni_plugins",
    ):
        assert runtime_role not in dep_roles

    tasks = yaml.safe_load((ROOT / "roles/kubelet/tasks/main.yml").read_text())
    include_task = tasks[0]
    assert include_task["when"] == "kubelet_manage_runtime | bool"
    assert (
        include_task["ansible.builtin.include_role"]["name"]
        == "{{ kubelet_runtime_role }}"
    )
    assert include_task["loop_control"]["loop_var"] == "kubelet_runtime_role"
    assert include_task["loop"] == [
        "vexxhost.containers.containerd",
        "vexxhost.containers.cri_tools",
        "vexxhost.containers.cni_plugins",
    ]


def test_disabling_kubelet_manage_runtime_does_not_shadow_explicit_containerd_handler(
    tmp_path,
):
    roles_dir = tmp_path / "roles"
    for role, files in {
        "fake_containerd": {
            "tasks/main.yml": (
                "- name: Update containerd\n"
                "  ansible.builtin.command: /bin/true\n"
                "  changed_when: true\n"
                "  loop: [a]\n"
                "  notify: Restart containerd\n"
            ),
            "handlers/main.yml": (
                "- name: Restart containerd\n"
                "  ansible.builtin.file:\n"
                f"    path: {tmp_path}/restarted\n"
                "    state: touch\n"
            ),
        },
        "fake_kubelet": {
            "defaults/main.yml": "kubelet_manage_runtime: true\n",
            "tasks/main.yml": (
                "- name: Manage container runtime\n"
                "  when: kubelet_manage_runtime | bool\n"
                "  ansible.builtin.include_role:\n"
                '    name: "{{ kubelet_runtime_role }}"\n'
                "  loop:\n"
                "    - fake_containerd\n"
                "  loop_control:\n"
                "    loop_var: kubelet_runtime_role\n"
            ),
        },
    }.items():
        for rel, body in files.items():
            target = roles_dir / role / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(body)

    playbook = tmp_path / "site.yml"
    playbook.write_text(
        "- hosts: localhost\n"
        "  connection: local\n"
        "  gather_facts: false\n"
        "  roles:\n"
        "    - role: fake_containerd\n"
        "      tags: [containerd]\n"
        "    - role: fake_kubelet\n"
        "      tags: [kubernetes]\n"
    )
    ansible_playbook = _ansible_playbook()

    # 1. With kubelet_manage_runtime=false and --tags containerd, handler must fire.
    result = subprocess.run(
        [
            ansible_playbook,
            "-i",
            "localhost,",
            str(playbook),
            "--tags",
            "containerd",
            "-e",
            "kubelet_manage_runtime=false",
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert (tmp_path / "restarted").exists()

    # 2. With kubelet_manage_runtime=true and --tags kubernetes, no loop_var collision warning.
    (tmp_path / "restarted").unlink()
    result_default = subprocess.run(
        [
            ansible_playbook,
            "-i",
            "localhost,",
            str(playbook),
            "--tags",
            "kubernetes",
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result_default.returncode == 0, result_default.stdout + result_default.stderr
    assert "loop variable 'item' is already in use" not in result_default.stderr
    assert (tmp_path / "restarted").exists()

    # 3. With kubelet_manage_runtime=false and --tags kubernetes, containerd does not run.
    (tmp_path / "restarted").unlink()
    result_skip = subprocess.run(
        [
            ansible_playbook,
            "-i",
            "localhost,",
            str(playbook),
            "--tags",
            "kubernetes",
            "-e",
            "kubelet_manage_runtime=false",
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result_skip.returncode == 0, result_skip.stdout + result_skip.stderr
    assert not (tmp_path / "restarted").exists()
