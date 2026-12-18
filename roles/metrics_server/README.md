# metrics-server

This role deploys Kubernetes [`metrics-server`](https://github.com/kubernetes-sigs/metrics-server)
using Helm to provide the Resource Metrics API (`metrics.k8s.io`) required by
`HorizontalPodAutoscaler` (HPA) and `kubectl top`.

`metrics_server` is opt-in when running `vexxhost.kubernetes.site`: set
`metrics_server_enabled: true` to deploy it as part of the site playbook, or
invoke `vexxhost.kubernetes.metrics_server` directly as a standalone role.

## Role Variables

- `metrics_server_helm_chart_repository`: OCI Helm chart reference
  (default: `oci://ghcr.io/vexxhost/charts/metrics-server`).
- `metrics_server_helm_chart_version`: Chart version to install.
- `metrics_server_helm_release_name`: Helm release name (default: `metrics-server`).
- `metrics_server_helm_release_namespace`: Target namespace (default: `kube-system`).
- `metrics_server_image_tag`: Container image tag for `metrics-server`.
- `metrics_server_image`: Full container image reference (supports tag and
  `tag@sha256:...` digest overrides).
- `metrics_server_kubelet_insecure_tls`: Pass `--kubelet-insecure-tls` when
  kubelets use self-signed serving certificates (default: `true`).
- `metrics_server_extra_args`: Additional CLI flags appended to `args` (default: `[]`).
- `metrics_server_node_selector`: Node selector map applied to the Deployment
  (default: `{}`).
- `metrics_server_helm_values`: Additional Helm values recursively merged on top
  of role defaults (default: `{}`).
