# Ansible collection for Kubernetes

- You MUST NOT review any of the charts in roles/*/files/chart (or any chart) since they are all vendored.
- All Helm charts MUST be consumed as OCI artifacts (`oci://...`), never from traditional HTTP Helm chart repositories (`chart_repo_url`) or vendored into the collection.
