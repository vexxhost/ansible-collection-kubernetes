# Cluster API

This role deploys the [Cluster API](https://cluster-api.sigs.k8s.io/) on a
Kubernetes cluster.

The role compares the providers you configure with the `Provider` objects that
`clusterctl` records in the management cluster. It upgrades providers whose
version changed with `clusterctl upgrade apply`, then installs missing ones
with `clusterctl init`. You can change versions or add providers on an existing
management cluster by running the role again.

## Add-on providers

`clusterctl` can also manage [add-on providers][addon-providers], which are
controllers that run next to Cluster API in the management cluster. List them
in `cluster_api_addon_providers`:

```yaml
cluster_api_runtime_sdk: true
cluster_api_addon_providers:
  - name: csr-approver
    version: 0.1.0
  - name: helm
    version: 0.6.6
  - name: cni
    version: 0.1.1
```

Add-on manifests are read from `files/providers/addon-<name>/v<version>` in
this role, so installs work without internet access. To use an add-on that
isn't bundled here, set `url` to its `addon-components.yaml`. The
`metadata.yaml` file must be next to it.

When `cluster_api_runtime_sdk` is `true`, the role passes
`EXP_RUNTIME_SDK=true` to `clusterctl`, patches `RuntimeSDK=true` onto an
existing core `capi-controller-manager` Deployment if its version did not
change, and applies any `extensionconfig.yaml` located next to an add-on's
local `addon-components.yaml` (waiting for `Discovered=True`). Set
`extension_config: false` on an add-on entry to skip registering its
`ExtensionConfig`, or set `extension_config` to a custom file path on the
target host (the role fails if an explicit path does not exist).

Add-ons are upgraded and get `cluster_api_node_selector` like the other
providers. Use `clusterctl_config` to set add-on variables or to override
images, for example to pull from a local registry:

```yaml
clusterctl_config:
  CSR_APPROVER_MAX_EXPIRATION: 720h
  images:
    addon-csr-approver/cluster-api-csr-approver:
      repository: registry.example.com/vexxhost
      tag: v0.1.0
    addon-helm/cluster-api-helm-controller:
      repository: registry.example.com/cluster-api-helm
      tag: v0.6.6
    addon-cni/cluster-api-addon-provider-cni:
      repository: registry.example.com/vexxhost
      tag: v0.1.1
```

`clusterctl` applies variables only when it installs or upgrades a provider.

### Bundled add-ons

| Name | Versions | Requires | Description |
|---|---|---|---|
| [`csr-approver`][csr-approver] | `0.1.0` | Cluster API 1.11 or later | Approves kubelet serving certificate requests in workload clusters after checking them against the Machine addresses. |
| [`helm`][caaph] | `0.6.6` | Cluster API 1.11 or later | Cluster API Add-on Provider for Helm (CAAPH), managing Helm releases on workload clusters via `HelmChartProxy` and `HelmReleaseProxy`. Upstream CAAPH manifests do not include a `node-role.kubernetes.io/control-plane:NoSchedule` toleration, so target nodes must be untainted (which `vexxhost.kubernetes.kubernetes` does by default). |
| [`cni`][cni-addon] | `0.1.1` | Cluster API 1.11 or later (1.12+ with `cluster_api_runtime_sdk: true` for upgrade hooks) and `helm` (`>= 0.6.2`) | Manages Cilium and Calico installation, adoption, and step-by-step upgrades on workload clusters via `ClusterCNI` and optional RuntimeSDK lifecycle hooks. |

[addon-providers]: https://cluster-api.sigs.k8s.io/developer/providers/contracts/clusterctl
[csr-approver]: https://github.com/vexxhost/cluster-api-csr-approver
[caaph]: https://github.com/kubernetes-sigs/cluster-api-addon-provider-helm
[cni-addon]: https://github.com/vexxhost/cluster-api-addon-provider-cni
