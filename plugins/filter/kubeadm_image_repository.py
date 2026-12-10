# Copyright (c) 2026 VEXXHOST, Inc.
# SPDX-License-Identifier: Apache-2.0

"""Reconcile explicitly owned registry fields while keeping cluster settings."""

from __future__ import absolute_import, division, print_function

__metaclass__ = type

import copy
import ipaddress
import re

from ansible.errors import AnsibleFilterError

DOCUMENTATION = r"""
---
name: kubeadm_image_repository
short_description: Reconcile imageRepository and dns.imageRepository in ClusterConfiguration
description:
  - Updates C(imageRepository) and C(dns.imageRepository) in a stored kubeadm
    C(ClusterConfiguration) mapping while preserving all other fields.
  - When targeting a default upstream registry (C(registry.k8s.io) or
    C(k8s.gcr.io)), removes any custom C(dns.imageRepository) override so
    kubeadm uses its native CoreDNS repository defaulting.
options:
  _input:
    description: Stored kubeadm C(ClusterConfiguration) mapping.
    type: dict
    required: true
  repository:
    description: Desired container image repository prefix without a URL scheme.
    type: str
    required: true
  default_repository:
    description: Default upstream registry to write when C(repository) is a default registry.
    type: str
    default: registry.k8s.io
author:
  - Rico Lin (@ricolin)
"""

EXAMPLES = r"""
- name: Point stored ClusterConfiguration at a mirror
  ansible.builtin.set_fact:
    cluster_cfg: "{{ stored_cfg | vexxhost.kubernetes.kubeadm_image_repository('mirror.example:5000/k8s') }}"
"""

RETURN = r"""
_value:
  description: Updated C(ClusterConfiguration) mapping.
  type: dict
"""

_DNS_LABEL = re.compile(r"^[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?$")
_IPV6_HOST = re.compile(r"^\[([^\]]+)\](?::([0-9]+))?$")
_PATH_SEGMENT = re.compile(r"^[a-z0-9]+(?:(?:[._]|__|[-]+)[a-z0-9]+)*$")


def _validate_host(host):
    ipv6 = _IPV6_HOST.match(host)
    if ipv6:
        addr, port = ipv6.group(1), ipv6.group(2)
        if "%" in addr:
            raise AnsibleFilterError(f"invalid IPv6 image repository host: {host!r}")
        try:
            ipaddress.IPv6Address(addr)
        except ValueError:
            raise AnsibleFilterError(f"invalid IPv6 image repository host: {host!r}")
        if port is not None and not (1 <= int(port) <= 65535):
            raise AnsibleFilterError(f"invalid image repository port: {host!r}")
        return
    if ":" in host:
        name, port = host.rsplit(":", 1)
        if not (port.isascii() and port.isdigit()) or not (1 <= int(port) <= 65535):
            raise AnsibleFilterError(f"invalid image repository port: {host!r}")
    else:
        name = host
    labels = name.split(".")
    if not name or any(not _DNS_LABEL.match(label) for label in labels):
        raise AnsibleFilterError(f"invalid image repository registry host: {host!r}")


def _validate_repository(repository):
    if (
        not isinstance(repository, str)
        or not repository
        or repository.startswith("/")
        or any(c.isspace() for c in repository)
        or "://" in repository
        or "@" in repository
    ):
        raise AnsibleFilterError(
            "image repository must be a nonempty image prefix without a URL scheme"
        )
    normalized = repository.rstrip("/")
    if not normalized or "//" in normalized:
        raise AnsibleFilterError(
            "image repository must be a nonempty image prefix without empty path segments"
        )
    parts = normalized.split("/")
    _validate_host(parts[0])
    for segment in parts[1:]:
        if not _PATH_SEGMENT.match(segment):
            raise AnsibleFilterError(
                f"invalid image repository path segment: {segment!r}"
            )
    return normalized


def kubeadm_image_repository(
    configuration,
    repository,
    default_repository="registry.k8s.io",
):
    if not isinstance(configuration, dict):
        raise AnsibleFilterError("ClusterConfiguration must be a mapping")
    normalized = _validate_repository(repository)
    default_repo = _validate_repository(default_repository)
    is_default = normalized.lower() in ("registry.k8s.io", "k8s.gcr.io")
    result = copy.deepcopy(configuration)
    if "dns" in result:
        if result["dns"] is None:
            result["dns"] = {}
        elif not isinstance(result["dns"], dict):
            raise AnsibleFilterError("Stored DNS configuration must be a mapping")
    if is_default:
        result["imageRepository"] = default_repo
        if "dns" in result:
            result["dns"].pop("imageRepository", None)
    else:
        result["imageRepository"] = normalized
        result.setdefault("dns", {})["imageRepository"] = normalized + "/coredns"
    return result


class FilterModule:
    def filters(self):
        return {"kubeadm_image_repository": kubeadm_image_repository}
