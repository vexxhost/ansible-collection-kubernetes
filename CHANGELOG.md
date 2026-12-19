# Changelog

## [4.2.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v4.1.0...v4.2.0) (2026-12-19)


### Features

* **metrics_server:** add opt-in Metrics Server role for HPA ([#390](https://github.com/vexxhost/ansible-collection-kubernetes/issues/390)) ([35fc7b3](https://github.com/vexxhost/ansible-collection-kubernetes/commit/35fc7b3e15f6949b464690e74ab4b7b8257101fd))

## [4.1.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v4.0.1...v4.1.0) (2026-12-12)


### Features

* **helm:** bump Helm to v3.22.2 and helm-diff to v3.15.16 ([#380](https://github.com/vexxhost/ansible-collection-kubernetes/issues/380)) ([e443bfb](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e443bfb8fd6de0018757aecfacaf01f7b7577fbc))

## [4.0.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v4.0.0...v4.0.1) (2026-12-10)


### Bug Fixes

* **envoy_gateway:** use v1.7.0 on Kubernetes &lt; 1.31 ([#381](https://github.com/vexxhost/ansible-collection-kubernetes/issues/381)) ([6b26a0c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6b26a0c3c848f6993f8fbb975914992c565bfea7))

## [4.0.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v3.6.0...v4.0.0) (2026-12-09)


### ⚠ BREAKING CHANGES

* the vexxhost.kubernetes.haproxy, vexxhost.kubernetes.keepalived and vexxhost.kubernetes.flux roles have been removed. Use vexxhost.kubernetes.kube_vip for the control plane VIP.

### Features

* **cert_manager:** add v1.21 support with Gateway API integration ([#377](https://github.com/vexxhost/ansible-collection-kubernetes/issues/377)) ([9f1097c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/9f1097c2249b9fab3b67780b56c348f6cfb8310e))
* **cluster_api:** bundle helm and cni add-ons with RuntimeSDK support ([#382](https://github.com/vexxhost/ansible-collection-kubernetes/issues/382)) ([4f3df76](https://github.com/vexxhost/ansible-collection-kubernetes/commit/4f3df76f2ad6c35f16f77287ce81e312bdf56e75))
* **envoy_gateway:** switch to OCI chart and upgrade to v1.10.0 ([#376](https://github.com/vexxhost/ansible-collection-kubernetes/issues/376)) ([a5a53ee](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a5a53ee75895686edb89a84f6fa6b61c084e22c6))


### Bug Fixes

* **coredns:** finish DNS reconciliation before kubelet upgrades ([#353](https://github.com/vexxhost/ansible-collection-kubernetes/issues/353)) ([91c3244](https://github.com/vexxhost/ansible-collection-kubernetes/commit/91c324410242ff895e433c6e2c9b3d0919c7594f))
* **kubeadm:** persist proxy disabling before addon upgrades ([#356](https://github.com/vexxhost/ansible-collection-kubernetes/issues/356)) ([d5e713c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/d5e713caa6226ef7c0866dbdf4772e7aa46f9dd9))
* **kubeadm:** reconcile stored image repositories ([#361](https://github.com/vexxhost/ansible-collection-kubernetes/issues/361)) ([ba7db31](https://github.com/vexxhost/ansible-collection-kubernetes/commit/ba7db315a43717a27194fa6f67278eed0970138b))
* **kubelet:** migrate hashes in live containerd records ([#379](https://github.com/vexxhost/ansible-collection-kubernetes/issues/379)) ([93f6c4a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/93f6c4ac3976304ae3567faac5e6671452496947))
* **kubernetes:** resolve the resize probe Node name ([#375](https://github.com/vexxhost/ansible-collection-kubernetes/issues/375)) ([8f56198](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8f561982132997f4d21342df9897fed7b7fe22af))
* **kubernetes:** resume incomplete controller upgrades ([#352](https://github.com/vexxhost/ansible-collection-kubernetes/issues/352)) ([4fca6f6](https://github.com/vexxhost/ansible-collection-kubernetes/commit/4fca6f64953b28e44a97ea053133e89ffbf6a1e5))


### Miscellaneous Chores

* drop unused haproxy, keepalived and flux roles ([#373](https://github.com/vexxhost/ansible-collection-kubernetes/issues/373)) ([82da2f8](https://github.com/vexxhost/ansible-collection-kubernetes/commit/82da2f89f75403f3bdac91e0085010cbbc9422fb))

## [3.6.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v3.5.1...v3.6.0) (2026-12-01)


### Features

* **kubernetes:** guard resize without pod QoS cgroups ([#348](https://github.com/vexxhost/ansible-collection-kubernetes/issues/348)) ([828b3e3](https://github.com/vexxhost/ansible-collection-kubernetes/commit/828b3e38d46318680b330be476e88d32b686deab))


### Bug Fixes

* **kubernetes:** set the kubelet cgroup driver on joining nodes ([#369](https://github.com/vexxhost/ansible-collection-kubernetes/issues/369)) ([49b1ade](https://github.com/vexxhost/ansible-collection-kubernetes/commit/49b1ade71ab1c3dea49c6e2ec3ad2bfe9b9c11ee))

## [3.5.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v3.5.0...v3.5.1) (2026-11-04)


### Bug Fixes

* **kubernetes_upgrade_check:** refuse kubelets that crash without QoS cgroups ([#345](https://github.com/vexxhost/ansible-collection-kubernetes/issues/345)) ([6c2ac22](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6c2ac22618499c98c5485c81ff53b7552b12e7d3))

## [3.5.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v3.4.0...v3.5.0) (2026-10-30)


### Features

* **cluster_api:** manage clusterctl add-on providers ([#319](https://github.com/vexxhost/ansible-collection-kubernetes/issues/319)) ([5ed9fb0](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5ed9fb0b54b5d5f7656c9f59631a83dd0f520b92))
* **kubelet:** switch to the new kubelet only during the node upgrade ([#328](https://github.com/vexxhost/ansible-collection-kubernetes/issues/328)) ([e51efa2](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e51efa26abf6762b432a0f61adee0438bf553193))
* **kubernetes:** add kubeadm argument overrides ([#322](https://github.com/vexxhost/ansible-collection-kubernetes/issues/322)) ([a9fd1f9](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a9fd1f9fd8815687d263076eec3f22cd4d53a185))
* **kubernetes:** allow upgrading the control plane without the kubelets ([#330](https://github.com/vexxhost/ansible-collection-kubernetes/issues/330)) ([35a3d92](https://github.com/vexxhost/ansible-collection-kubernetes/commit/35a3d9272ee4a98019bcac07159ae5f531b7622f))
* **kubernetes:** keep containers running across the 1.31 kubelet upgrade ([#327](https://github.com/vexxhost/ansible-collection-kubernetes/issues/327)) ([f8be23d](https://github.com/vexxhost/ansible-collection-kubernetes/commit/f8be23d90abc7b920453433e6e37c5bbf6994a54))
* **kubernetes:** manage kubeadm patches ([#323](https://github.com/vexxhost/ansible-collection-kubernetes/issues/323)) ([4f10688](https://github.com/vexxhost/ansible-collection-kubernetes/commit/4f106884fd12ddf26d006a09bcea812d4b167996))
* **kubernetes:** render kubeadm v1beta4 configuration on 1.31+ ([#307](https://github.com/vexxhost/ansible-collection-kubernetes/issues/307)) ([d931e45](https://github.com/vexxhost/ansible-collection-kubernetes/commit/d931e45c4ddb24108598d168976c3538e7eef9b2))
* **kubernetes:** upgrade control plane nodes one at a time with health checks ([#324](https://github.com/vexxhost/ansible-collection-kubernetes/issues/324)) ([9aead81](https://github.com/vexxhost/ansible-collection-kubernetes/commit/9aead81b6e60899a77af3a0aef27e9d1f71bfac1))


### Bug Fixes

* **helm:** configure the plugins directory instead of asking helm ([#303](https://github.com/vexxhost/ansible-collection-kubernetes/issues/303)) ([cfffeca](https://github.com/vexxhost/ansible-collection-kubernetes/commit/cfffecad84d2e01df62e047c31e39fe2050e4c00))
* **kube_vip:** stop super-admin.conf from becoming a directory ([#304](https://github.com/vexxhost/ansible-collection-kubernetes/issues/304)) ([1a51456](https://github.com/vexxhost/ansible-collection-kubernetes/commit/1a5145607725aa1fe88e269e608d2f269d882806))
* **kubernetes_upgrade_check:** guard worker-only runs and downgrades ([#305](https://github.com/vexxhost/ansible-collection-kubernetes/issues/305)) ([35a7ba3](https://github.com/vexxhost/ansible-collection-kubernetes/commit/35a7ba31dd8773418a2fa9ca822cb06c7eff3f3c))
* **kubernetes:** keep in-place pod resize off on 1.33 and 1.34 ([#332](https://github.com/vexxhost/ansible-collection-kubernetes/issues/332)) ([bb34d22](https://github.com/vexxhost/ansible-collection-kubernetes/commit/bb34d22901e99d04fed1b723e59a38abb890ac0a))
* **kubernetes:** keep role arguments in the stored kubeadm configuration ([#302](https://github.com/vexxhost/ansible-collection-kubernetes/issues/302)) ([a3b4410](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a3b4410f32550865825dcb46812b38f12658d6f2))
* **kubernetes:** match the kubelet cgroup driver to containerd ([#340](https://github.com/vexxhost/ansible-collection-kubernetes/issues/340)) ([fcf46fe](https://github.com/vexxhost/ansible-collection-kubernetes/commit/fcf46fe152d7ae6a68f317e080e3153c5760bc55)), closes [#339](https://github.com/vexxhost/ansible-collection-kubernetes/issues/339)
* **kubernetes:** remove kube-proxy after upgrades ([#312](https://github.com/vexxhost/ansible-collection-kubernetes/issues/312)) ([b3ef983](https://github.com/vexxhost/ansible-collection-kubernetes/commit/b3ef983d79fca2810b2f1400831289b8bad1fc3f))
* **kubernetes:** retry the node check after a control plane kubelet upgrade ([#341](https://github.com/vexxhost/ansible-collection-kubernetes/issues/341)) ([195d5b6](https://github.com/vexxhost/ansible-collection-kubernetes/commit/195d5b6fcc7f473d26ebd55c9f23db1e28cc4e9e))
* **kubernetes:** seed kubelet resize state when moving to 1.35 ([#326](https://github.com/vexxhost/ansible-collection-kubernetes/issues/326)) ([19eb928](https://github.com/vexxhost/ansible-collection-kubernetes/commit/19eb9286dffa6d1b864e2e90d54d2924d96854ef))
* **kubernetes:** stop disabling pod QoS cgroups on new nodes ([#331](https://github.com/vexxhost/ansible-collection-kubernetes/issues/331)) ([da3716f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/da3716f84b725d1d0e38167880f42c3417c45a23))
* **kubernetes:** wait for 1.28 before requiring TLS 1.3 on etcd ([#343](https://github.com/vexxhost/ansible-collection-kubernetes/issues/343)) ([d986c16](https://github.com/vexxhost/ansible-collection-kubernetes/commit/d986c166bc4eb978aff1617854a5b9f982472c90))
* **kubernetes:** write the kubelet actuated pod state when moving to 1.35 ([#342](https://github.com/vexxhost/ansible-collection-kubernetes/issues/342)) ([2ee7199](https://github.com/vexxhost/ansible-collection-kubernetes/commit/2ee7199dc6559270f4dd0372b9eea08b60d2eb9b))

## [3.4.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v3.3.0...v3.4.0) (2026-09-09)


### Features

* **kube_vip:** make Service management configurable in BGP mode ([#301](https://github.com/vexxhost/ansible-collection-kubernetes/issues/301)) ([f702932](https://github.com/vexxhost/ansible-collection-kubernetes/commit/f70293289022b9667b962408a61b47eb3e45ae47))


### Bug Fixes

* **kubelet:** use boolean swap condition ([#292](https://github.com/vexxhost/ansible-collection-kubernetes/issues/292)) ([0e3f6fd](https://github.com/vexxhost/ansible-collection-kubernetes/commit/0e3f6fd9bd0ba5ca9bfb57b79530083dac9d1e82))
* small but important changes ([#294](https://github.com/vexxhost/ansible-collection-kubernetes/issues/294)) ([8b8e4cc](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8b8e4ccc3594044ced333222d47021cc35fae1ac))

## [3.3.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v3.2.0...v3.3.0) (2026-06-18)


### Features

* **cert_manager:** switch from vendored chart to OCI ([#284](https://github.com/vexxhost/ansible-collection-kubernetes/issues/284)) ([a789556](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a7895567d7a7cac653e096bc18c8089bc7c20490))

## [3.2.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v3.1.0...v3.2.0) (2026-06-08)


### Features

* **cluster_api:** add CAPI 1.13.2 support ([#279](https://github.com/vexxhost/ansible-collection-kubernetes/issues/279)) ([4ee7c85](https://github.com/vexxhost/ansible-collection-kubernetes/commit/4ee7c855859098d518937e1b34ad6dbef952df20))

## [3.1.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v3.0.1...v3.1.0) (2026-04-22)


### Features

* add capo 0.12.7 ([#267](https://github.com/vexxhost/ansible-collection-kubernetes/issues/267)) ([411eb6a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/411eb6ae07e1198a51711496a25242fd93cbbda4))


### Bug Fixes

* **kubelet:** add retry logic to package installation tasks ([#262](https://github.com/vexxhost/ansible-collection-kubernetes/issues/262)) ([d9225a6](https://github.com/vexxhost/ansible-collection-kubernetes/commit/d9225a6fbc56fd91d8f476d90b87b374be3eb23c))

## [3.0.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v3.0.0...v3.0.1) (2026-03-31)


### Reverts

* upgrade cert-manager chart to v1.15.5 ([#253](https://github.com/vexxhost/ansible-collection-kubernetes/issues/253)) ([#255](https://github.com/vexxhost/ansible-collection-kubernetes/issues/255)) ([cfc0cb3](https://github.com/vexxhost/ansible-collection-kubernetes/commit/cfc0cb301fa1d0f7ca213e9fe6f790f5d64b9d08))

## [3.0.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.8.1...v3.0.0) (2026-03-30)


### ⚠ BREAKING CHANGES

* cert-manager upgraded from v1.11.5 to v1.15.5.

### Features

* upgrade cert-manager chart to v1.15.5 ([#253](https://github.com/vexxhost/ansible-collection-kubernetes/issues/253)) ([133afa8](https://github.com/vexxhost/ansible-collection-kubernetes/commit/133afa8a9305f417f5ca3443d466784fe2eb99fb))

## [2.8.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.8.0...v2.8.1) (2026-03-30)


### Reverts

* upgrade cert-manager chart ([#247](https://github.com/vexxhost/ansible-collection-kubernetes/issues/247)) ([#251](https://github.com/vexxhost/ansible-collection-kubernetes/issues/251)) ([dbfa92a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/dbfa92a838fde2f57f9457e3e109a91587768439))

## [2.8.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.7.1...v2.8.0) (2026-03-30)


### Features

* upgrade cert-manager chart ([#247](https://github.com/vexxhost/ansible-collection-kubernetes/issues/247)) ([51a4c04](https://github.com/vexxhost/ansible-collection-kubernetes/commit/51a4c048791c3b6c5f78b74d2063ba3c42858c8d))

## [2.7.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.7.0...v2.7.1) (2026-03-25)


### Miscellaneous Chores

* release 2.7.1 ([6e50c76](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6e50c768c7ce0aeef1598672617aa514653cec4c))

## [2.7.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.6.0...v2.7.0) (2026-03-25)


### Features

* envoy_gateway_gateway_class_parameters_ref option ([#243](https://github.com/vexxhost/ansible-collection-kubernetes/issues/243)) ([09dba18](https://github.com/vexxhost/ansible-collection-kubernetes/commit/09dba18bc4b6510c35e2c6e43374188239310ec5))

## [2.6.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.5.1...v2.6.0) (2026-03-18)


### Features

* add Envoy Gateway role as ingress-nginx replacement ([#238](https://github.com/vexxhost/ansible-collection-kubernetes/issues/238)) ([e7adf9e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e7adf9e13ffb2af8bf9dd27c7508f4044f30ecd2))
* add Kubernetes log collection to molecule CI post-run ([#240](https://github.com/vexxhost/ansible-collection-kubernetes/issues/240)) ([5d0bf8e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5d0bf8efe2384b41b6787a257a92f586d2b937e9))

## [2.5.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.5.0...v2.5.1) (2026-02-16)


### Bug Fixes

* prevent empty argument in kubeadm init command ([#220](https://github.com/vexxhost/ansible-collection-kubernetes/issues/220)) ([b5a8cdb](https://github.com/vexxhost/ansible-collection-kubernetes/commit/b5a8cdb965edc437a1bc10871bd42533132b8409))
* Replace deprecated cdn.dl.k8s.io with dl.k8s.io ([#231](https://github.com/vexxhost/ansible-collection-kubernetes/issues/231)) ([2a2746f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/2a2746fd4d1c8e8fdc7e34038f1b2e00c85bd78e))

## [2.5.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.4.1...v2.5.0) (2025-11-05)


### Features

* Add kustomize module for kubectl kustomize operations ([#209](https://github.com/vexxhost/ansible-collection-kubernetes/issues/209)) ([09e0a30](https://github.com/vexxhost/ansible-collection-kubernetes/commit/09e0a300de3d266c0f747e88cb6d41b8e3d5d740))
* Set node selector for ORC components ([#206](https://github.com/vexxhost/ansible-collection-kubernetes/issues/206)) ([cab1d3d](https://github.com/vexxhost/ansible-collection-kubernetes/commit/cab1d3ddae323f075eb43269689643d52ef1e1e4))


### Bug Fixes

* update debian nodeset names and labels to debian-trixie ([#211](https://github.com/vexxhost/ansible-collection-kubernetes/issues/211)) ([26eaa1e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/26eaa1ebe3d1a69a2350620495bdeee6f4ee5c43))
* Update orc manager memory limits ([#207](https://github.com/vexxhost/ansible-collection-kubernetes/issues/207)) ([6e067b6](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6e067b691432a6e70652f670898dc0549ea98c82))

## [2.4.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.4.0...v2.4.1) (2025-11-04)


### Bug Fixes

* ci and lint ([#208](https://github.com/vexxhost/ansible-collection-kubernetes/issues/208)) ([29df9b5](https://github.com/vexxhost/ansible-collection-kubernetes/commit/29df9b5b355afa4422555ce45ed16f0159118c2a))
* ignore_errors on replacement ([2f35c5e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/2f35c5e054d8a6004e1bfc995ed987391b2767fc))
* remove unused register ([da3da50](https://github.com/vexxhost/ansible-collection-kubernetes/commit/da3da506c416c17cb340bcc61e3848295ef53054))
* use pem format for ca bundle ([#201](https://github.com/vexxhost/ansible-collection-kubernetes/issues/201)) ([1c27827](https://github.com/vexxhost/ansible-collection-kubernetes/commit/1c27827faaa29a8a3e01cfc1a8445331a28846c4))

## [2.4.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.3.2...v2.4.0) (2025-09-19)


### Features

* add script for k8s version bump ([#197](https://github.com/vexxhost/ansible-collection-kubernetes/issues/197)) ([2ab2179](https://github.com/vexxhost/ansible-collection-kubernetes/commit/2ab21793a421b6a478c4cf2c3aa5b4ca78750977))


### Bug Fixes

* enable kube_vip_skip_ha_cleanup ([b9e3c45](https://github.com/vexxhost/ansible-collection-kubernetes/commit/b9e3c45216f3ecd45598d5c198eac89ffd2ff5a2))

## [2.3.2](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.3.1...v2.3.2) (2025-09-03)


### Dependencies

* upgrade the min k8s collection requirement ([#194](https://github.com/vexxhost/ansible-collection-kubernetes/issues/194)) ([95fa775](https://github.com/vexxhost/ansible-collection-kubernetes/commit/95fa775674c8bc0793436f3631deac61ec392487))

## [2.3.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.3.0...v2.3.1) (2025-07-30)


### Bug Fixes

* skip all tasks if kube_vip_enabled is false ([#178](https://github.com/vexxhost/ansible-collection-kubernetes/issues/178)) ([8c66ecc](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8c66ecc637e9976ac4f178bcbafd49351b519e2f))

## [2.3.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v2.2.0...v2.3.0) (2025-07-24)


### Features

* allow set capo instance creation timeout ([#161](https://github.com/vexxhost/ansible-collection-kubernetes/issues/161)) ([2376ef9](https://github.com/vexxhost/ansible-collection-kubernetes/commit/2376ef95951b0ba8916ad63939f4e7bb67e693b2))
* replace kube-proxy with cni functionality ([#105](https://github.com/vexxhost/ansible-collection-kubernetes/issues/105)) ([3438c0d](https://github.com/vexxhost/ansible-collection-kubernetes/commit/3438c0d39fb0c76046711eb8dca2c0b16b24058e))


### Bug Fixes

* cert-manager custom volumemount for /etc/ssl/certs ([#164](https://github.com/vexxhost/ansible-collection-kubernetes/issues/164)) ([9e65a58](https://github.com/vexxhost/ansible-collection-kubernetes/commit/9e65a58fd3c5ecb56ef9bc552156264e464e8696))
* **ci:** update path for unit tests ([a14d0e0](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a14d0e0ae43659fd1e5edc90b209a250eb0313cf))
* Ensure dbus is installed on Debian to set hostname ([#163](https://github.com/vexxhost/ansible-collection-kubernetes/issues/163)) ([4a62afe](https://github.com/vexxhost/ansible-collection-kubernetes/commit/4a62afead2d5035b09f6e827b667d62c7b5e876c))

## [1.14.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.13.4...v1.14.0) (2024-06-04)


### Features

* add multi_copy mode ([#85](https://github.com/vexxhost/ansible-collection-kubernetes/issues/85)) ([9fac93a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/9fac93a4d9a7e9c117f9d73796e3cd6edf20e396))


### Bug Fixes

* Check that resources are in kubeadm-config configmap before using them ([#102](https://github.com/vexxhost/ansible-collection-kubernetes/issues/102)) ([896d670](https://github.com/vexxhost/ansible-collection-kubernetes/commit/896d67092706d01b6fb9d7f4856750819f8898cf))
* install python3-cryptography in containers ([#117](https://github.com/vexxhost/ansible-collection-kubernetes/issues/117)) ([#118](https://github.com/vexxhost/ansible-collection-kubernetes/issues/118)) ([d051c4e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/d051c4e7634ccc861782863eba73524e89d2f7d3))

## [1.13.4](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.13.3...v1.13.4) (2024-04-01)


### Miscellaneous Chores

* release 1.13.3 ([1673e4a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/1673e4a1e0e05374b8eaeff1c6049fa4b49e2f8f))
* release 1.13.4 ([2b0ef1d](https://github.com/vexxhost/ansible-collection-kubernetes/commit/2b0ef1d4be7e3c89c539874dc6391c5cc7149687))

## [1.13.3](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.13.3...v1.13.3) (2024-04-01)


### Miscellaneous Chores

* release 1.13.3 ([1673e4a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/1673e4a1e0e05374b8eaeff1c6049fa4b49e2f8f))

## [1.13.3](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.13.2...v1.13.3) (2024-04-01)


### Bug Fixes

* Update kubeadm.yaml.j2 ([53aff31](https://github.com/vexxhost/ansible-collection-kubernetes/commit/53aff31d8003042f65543ec8ce785b1f3ab9014f))

## [1.13.2](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.13.1...v1.13.2) (2024-03-26)


### Bug Fixes

* **cilium:** bump to 1.14.8 ([#111](https://github.com/vexxhost/ansible-collection-kubernetes/issues/111)) ([656638c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/656638c8718ec86d7a12c6e01a8038a81d484be2))

## [1.13.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.13.1...v1.13.1) (2024-03-22)


### Features

* add capi ([6f5a8f1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6f5a8f149c043e8ad285f34eab0a0e247dd7cb4b))
* add k8s 1.28 support ([#91](https://github.com/vexxhost/ansible-collection-kubernetes/issues/91)) ([6c96168](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6c96168f1ac6e6a09c1059812952684acc011694))
* add k8s cluster upgrade playbook ([#71](https://github.com/vexxhost/ansible-collection-kubernetes/issues/71)) ([e0ea977](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e0ea97787761ac30ba59b5367f364c095c3a58bf))
* add offline installs for capi ([#56](https://github.com/vexxhost/ansible-collection-kubernetes/issues/56)) ([cdf3ddb](https://github.com/vexxhost/ansible-collection-kubernetes/commit/cdf3ddbca0b1da08ee73885de45ac4456d9f2c56))
* adopt to vexxhost.containers ([7a65ec2](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7a65ec29329e62761a6dd3705778b26e3cc29718))
* Allow custom ca certificates for K8s cluster ([b22a38a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/b22a38a29d17f2318d566f7ee0e4b9488fd62440))
* **helm:** add role ([a3e74bc](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a3e74bc086d4352e69820dddf8ea5e1f2dd3a8f2))
* **k8s:** add roles ([#2](https://github.com/vexxhost/ansible-collection-kubernetes/issues/2)) ([7d883be](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7d883be1c411d4eb5a9f43c443f21f37c8390650))
* **role:cilium:** Upgrade cilium version ([e783aad](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e783aad4190a797c3037849f176e07b179aace23))
* Set node selector for CAPI components ([6719b63](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6719b639696c067ad70030dd0c11b8279470b91e))
* support multiple k8s versions ([7b03230](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7b03230dbc29869df921c90fb59c9ce6bd5feab8))
* switch to kube-vip ([#90](https://github.com/vexxhost/ansible-collection-kubernetes/issues/90)) ([551188d](https://github.com/vexxhost/ansible-collection-kubernetes/commit/551188dbd7a5dd2009134a7075f4ba4463375bdb))
* update CAPI release ([faf7048](https://github.com/vexxhost/ansible-collection-kubernetes/commit/faf7048aa167314b850b1b4fff817472d5688b4c))
* upgrade CAPI version to 1.5.1 ([#62](https://github.com/vexxhost/ansible-collection-kubernetes/issues/62)) ([65f8a63](https://github.com/vexxhost/ansible-collection-kubernetes/commit/65f8a63ea06d062334822330f3d958f98d5f7e2a))
* upgrade cluster api version ([#103](https://github.com/vexxhost/ansible-collection-kubernetes/issues/103)) ([afa3586](https://github.com/vexxhost/ansible-collection-kubernetes/commit/afa35869cda338317d42541ebff6152b14001267))


### Bug Fixes

* add checksums + linters ([e1956c1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e1956c1d0e32835ff5f9ebb877ec4911459277bc))
* add missing role change ([9a37f6f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/9a37f6fa17a36254a86904876c026fc7ef4dbed6))
* add synchornize workaround ([db81203](https://github.com/vexxhost/ansible-collection-kubernetes/commit/db81203c80ba2e37f0a04054861fa1db8f306558))
* adjust package dependencies for rocky linux ([c698d41](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c698d413591fc10838133e0c4b22e1113ea358f7))
* avoid trailing slash with prefix ([5a3f11e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5a3f11e6bf9601adc03e014aab8857742e1a9e24))
* bump cilium version ([5b12aeb](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5b12aeb647a15b6f83513752897ad449741daca4))
* **containerd:** bump to 100G ([858e977](https://github.com/vexxhost/ansible-collection-kubernetes/commit/858e977e4a8532a5375422f140cb120183ef6648))
* **containerd:** properly forget package ([2bbb2f7](https://github.com/vexxhost/ansible-collection-kubernetes/commit/2bbb2f7eb9c96c48df8cde99d57a2d74fc5f95b8))
* **containerd:** re-add missing containerd_download_unarchive_dest ([74a58af](https://github.com/vexxhost/ansible-collection-kubernetes/commit/74a58afa0616fe6c27c45bd571de7f50473eca52))
* fix the condition for k8s upgrade version check ([#97](https://github.com/vexxhost/ansible-collection-kubernetes/issues/97)) ([449c5bf](https://github.com/vexxhost/ansible-collection-kubernetes/commit/449c5bf1a118340d51873d1b12e08a9511c2f208))
* forget packages instead of remove them ([eda79d4](https://github.com/vexxhost/ansible-collection-kubernetes/commit/eda79d4551f3764df0e7747c39a48c3b565a020b))
* Grant write perms to gh token ([6b4aea7](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6b4aea7885b1d31318a597f088e4f1ba456af67d))
* **helm:** install curl-minimal for el9 ([420af8a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/420af8a87b16453c63630ae676dbc56f68db679f))
* idempotence ([3d05147](https://github.com/vexxhost/ansible-collection-kubernetes/commit/3d0514753f2393c16cc0e65bd770855280133978))
* loosen kubernetes.core to above 2.3.2 ([f7ce48f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/f7ce48fa3d61949d9ae9c75f8d1fb6efd7e59733))
* Make a workaround for run_once of token generation ([74040c8](https://github.com/vexxhost/ansible-collection-kubernetes/commit/74040c805a15f62b8cf8a399a6ba8aecaa25f107))
* make kube component versioning consistent ([8d6df7e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8d6df7e82794b9337da12d5fcf46ae865b1d8c44))
* migrate kube api port to 6443 for all controlplane components ([#99](https://github.com/vexxhost/ansible-collection-kubernetes/issues/99)) ([be832dc](https://github.com/vexxhost/ansible-collection-kubernetes/commit/be832dc8146936a984c459d34dedec017bfaa50c))
* only override if registry isn't default ([3270fdd](https://github.com/vexxhost/ansible-collection-kubernetes/commit/3270fdddaed5d86e8c133dce510939af6154bfbf))
* refactor {atmosphere,kubernetes}_image_repository ([4ffc20b](https://github.com/vexxhost/ansible-collection-kubernetes/commit/4ffc20bd032715c953cca91c32843db9fd70e5d1))
* remove containerd from github workflows ([090d958](https://github.com/vexxhost/ansible-collection-kubernetes/commit/090d958f71535c1d987bd8e0468684cfffd59d8b))
* remove download_artifact from cluster-api verify ([a0cd39c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a0cd39cf6db617807c2342820581ba0520a63ad5))
* remove forget_package molecule ([340d67d](https://github.com/vexxhost/ansible-collection-kubernetes/commit/340d67d82428d36f31dfd6c40d15e8511ff62c72))
* restore symlinks ([7648382](https://github.com/vexxhost/ansible-collection-kubernetes/commit/76483827bd1aef073b280ebce2b573ea3714df14))
* revert distro package dependencies ([761277a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/761277a7478d6978f254ac07ba381ddfab9a6ae1))
* rhel9 ulimit for containerd ([8403e6f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8403e6f8020a371d6d3d0db27269303d6a5d84f8))
* Set default values for imagePullPolicy in kubeadmConfigSpec of CRDs ([ebf9dd1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/ebf9dd100ef133153d1632e786a771440bc0d420))
* tune kube-vip ([#92](https://github.com/vexxhost/ansible-collection-kubernetes/issues/92)) ([a1ea542](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a1ea5426e3ad0bc7d03b7caff5a6656957a867ee))
* Update CAPO version ([#58](https://github.com/vexxhost/ansible-collection-kubernetes/issues/58)) ([c204d44](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c204d448d535d7442e97549d4980d85c429cf22a))
* use kubelet_hostname instead of inventory_hostname_short ([5c08c72](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5c08c72a944c2cc53f1eca09eecf7112b6805a53))
* Use kubelet_hostname instead of inventory_hostname_short ([#101](https://github.com/vexxhost/ansible-collection-kubernetes/issues/101)) ([5711e3c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5711e3ccc634d3fd523f7a449fb2b2fd936544c6))
* use SSH ARGs from command line if provided ([39fcd5c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/39fcd5c14ade33f17ae79a942ffcb748689c6724))


### Documentation

* add upgrade docs ([#40](https://github.com/vexxhost/ansible-collection-kubernetes/issues/40)) ([e9cb5dd](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e9cb5dd8dfdca8f2872eccd37fe26707a0b44dca))


### Miscellaneous Chores

* adopt vexxhost.containers 1.2.0 ([658000c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/658000cca674d98024bdf63919dd14b62a99917a))
* release 1.11.1 ([c0524b0](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c0524b04abeb82f22d5ba88c81a635887e49108b))
* release 1.12.0 ([17c4e05](https://github.com/vexxhost/ansible-collection-kubernetes/commit/17c4e05e16b52eaac02d69b831855c9c6dc7ed94))
* release 1.7.1 ([c80912b](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c80912bf15c06ef98ecef9315438d3ee64549457))

## [1.13.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.13.0...v1.13.1) (2024-03-22)


### Miscellaneous Chores

* adopt vexxhost.containers 1.2.0 ([658000c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/658000cca674d98024bdf63919dd14b62a99917a))

## [1.13.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.12.1...v1.13.0) (2024-03-13)


### Features

* upgrade cluster api version ([#103](https://github.com/vexxhost/ansible-collection-kubernetes/issues/103)) ([afa3586](https://github.com/vexxhost/ansible-collection-kubernetes/commit/afa35869cda338317d42541ebff6152b14001267))


### Bug Fixes

* Use kubelet_hostname instead of inventory_hostname_short ([#101](https://github.com/vexxhost/ansible-collection-kubernetes/issues/101)) ([5711e3c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5711e3ccc634d3fd523f7a449fb2b2fd936544c6))

## [1.12.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.12.0...v1.12.1) (2023-12-27)


### Bug Fixes

* fix the condition for k8s upgrade version check ([#97](https://github.com/vexxhost/ansible-collection-kubernetes/issues/97)) ([449c5bf](https://github.com/vexxhost/ansible-collection-kubernetes/commit/449c5bf1a118340d51873d1b12e08a9511c2f208))
* migrate kube api port to 6443 for all controlplane components ([#99](https://github.com/vexxhost/ansible-collection-kubernetes/issues/99)) ([be832dc](https://github.com/vexxhost/ansible-collection-kubernetes/commit/be832dc8146936a984c459d34dedec017bfaa50c))

## [1.12.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.11.1...v1.12.0) (2023-12-15)


### Features

* add capi ([6f5a8f1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6f5a8f149c043e8ad285f34eab0a0e247dd7cb4b))
* add k8s 1.28 support ([#91](https://github.com/vexxhost/ansible-collection-kubernetes/issues/91)) ([6c96168](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6c96168f1ac6e6a09c1059812952684acc011694))
* add k8s cluster upgrade playbook ([#71](https://github.com/vexxhost/ansible-collection-kubernetes/issues/71)) ([e0ea977](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e0ea97787761ac30ba59b5367f364c095c3a58bf))
* add offline installs for capi ([#56](https://github.com/vexxhost/ansible-collection-kubernetes/issues/56)) ([cdf3ddb](https://github.com/vexxhost/ansible-collection-kubernetes/commit/cdf3ddbca0b1da08ee73885de45ac4456d9f2c56))
* adopt to vexxhost.containers ([7a65ec2](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7a65ec29329e62761a6dd3705778b26e3cc29718))
* Allow custom ca certificates for K8s cluster ([b22a38a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/b22a38a29d17f2318d566f7ee0e4b9488fd62440))
* **helm:** add role ([a3e74bc](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a3e74bc086d4352e69820dddf8ea5e1f2dd3a8f2))
* **k8s:** add roles ([#2](https://github.com/vexxhost/ansible-collection-kubernetes/issues/2)) ([7d883be](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7d883be1c411d4eb5a9f43c443f21f37c8390650))
* **role:cilium:** Upgrade cilium version ([e783aad](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e783aad4190a797c3037849f176e07b179aace23))
* Set node selector for CAPI components ([6719b63](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6719b639696c067ad70030dd0c11b8279470b91e))
* support multiple k8s versions ([7b03230](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7b03230dbc29869df921c90fb59c9ce6bd5feab8))
* switch to kube-vip ([#90](https://github.com/vexxhost/ansible-collection-kubernetes/issues/90)) ([551188d](https://github.com/vexxhost/ansible-collection-kubernetes/commit/551188dbd7a5dd2009134a7075f4ba4463375bdb))
* update CAPI release ([faf7048](https://github.com/vexxhost/ansible-collection-kubernetes/commit/faf7048aa167314b850b1b4fff817472d5688b4c))
* upgrade CAPI version to 1.5.1 ([#62](https://github.com/vexxhost/ansible-collection-kubernetes/issues/62)) ([65f8a63](https://github.com/vexxhost/ansible-collection-kubernetes/commit/65f8a63ea06d062334822330f3d958f98d5f7e2a))


### Bug Fixes

* add checksums + linters ([e1956c1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e1956c1d0e32835ff5f9ebb877ec4911459277bc))
* add missing role change ([9a37f6f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/9a37f6fa17a36254a86904876c026fc7ef4dbed6))
* add synchornize workaround ([db81203](https://github.com/vexxhost/ansible-collection-kubernetes/commit/db81203c80ba2e37f0a04054861fa1db8f306558))
* adjust package dependencies for rocky linux ([c698d41](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c698d413591fc10838133e0c4b22e1113ea358f7))
* avoid trailing slash with prefix ([5a3f11e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5a3f11e6bf9601adc03e014aab8857742e1a9e24))
* bump cilium version ([5b12aeb](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5b12aeb647a15b6f83513752897ad449741daca4))
* **containerd:** bump to 100G ([858e977](https://github.com/vexxhost/ansible-collection-kubernetes/commit/858e977e4a8532a5375422f140cb120183ef6648))
* **containerd:** properly forget package ([2bbb2f7](https://github.com/vexxhost/ansible-collection-kubernetes/commit/2bbb2f7eb9c96c48df8cde99d57a2d74fc5f95b8))
* **containerd:** re-add missing containerd_download_unarchive_dest ([74a58af](https://github.com/vexxhost/ansible-collection-kubernetes/commit/74a58afa0616fe6c27c45bd571de7f50473eca52))
* forget packages instead of remove them ([eda79d4](https://github.com/vexxhost/ansible-collection-kubernetes/commit/eda79d4551f3764df0e7747c39a48c3b565a020b))
* Grant write perms to gh token ([6b4aea7](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6b4aea7885b1d31318a597f088e4f1ba456af67d))
* **helm:** install curl-minimal for el9 ([420af8a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/420af8a87b16453c63630ae676dbc56f68db679f))
* idempotence ([3d05147](https://github.com/vexxhost/ansible-collection-kubernetes/commit/3d0514753f2393c16cc0e65bd770855280133978))
* loosen kubernetes.core to above 2.3.2 ([f7ce48f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/f7ce48fa3d61949d9ae9c75f8d1fb6efd7e59733))
* Make a workaround for run_once of token generation ([74040c8](https://github.com/vexxhost/ansible-collection-kubernetes/commit/74040c805a15f62b8cf8a399a6ba8aecaa25f107))
* make kube component versioning consistent ([8d6df7e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8d6df7e82794b9337da12d5fcf46ae865b1d8c44))
* only override if registry isn't default ([3270fdd](https://github.com/vexxhost/ansible-collection-kubernetes/commit/3270fdddaed5d86e8c133dce510939af6154bfbf))
* refactor {atmosphere,kubernetes}_image_repository ([4ffc20b](https://github.com/vexxhost/ansible-collection-kubernetes/commit/4ffc20bd032715c953cca91c32843db9fd70e5d1))
* remove containerd from github workflows ([090d958](https://github.com/vexxhost/ansible-collection-kubernetes/commit/090d958f71535c1d987bd8e0468684cfffd59d8b))
* remove download_artifact from cluster-api verify ([a0cd39c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a0cd39cf6db617807c2342820581ba0520a63ad5))
* remove forget_package molecule ([340d67d](https://github.com/vexxhost/ansible-collection-kubernetes/commit/340d67d82428d36f31dfd6c40d15e8511ff62c72))
* restore symlinks ([7648382](https://github.com/vexxhost/ansible-collection-kubernetes/commit/76483827bd1aef073b280ebce2b573ea3714df14))
* revert distro package dependencies ([761277a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/761277a7478d6978f254ac07ba381ddfab9a6ae1))
* rhel9 ulimit for containerd ([8403e6f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8403e6f8020a371d6d3d0db27269303d6a5d84f8))
* Set default values for imagePullPolicy in kubeadmConfigSpec of CRDs ([ebf9dd1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/ebf9dd100ef133153d1632e786a771440bc0d420))
* tune kube-vip ([#92](https://github.com/vexxhost/ansible-collection-kubernetes/issues/92)) ([a1ea542](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a1ea5426e3ad0bc7d03b7caff5a6656957a867ee))
* Update CAPO version ([#58](https://github.com/vexxhost/ansible-collection-kubernetes/issues/58)) ([c204d44](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c204d448d535d7442e97549d4980d85c429cf22a))
* use kubelet_hostname instead of inventory_hostname_short ([5c08c72](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5c08c72a944c2cc53f1eca09eecf7112b6805a53))
* use SSH ARGs from command line if provided ([39fcd5c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/39fcd5c14ade33f17ae79a942ffcb748689c6724))


### Documentation

* add upgrade docs ([#40](https://github.com/vexxhost/ansible-collection-kubernetes/issues/40)) ([e9cb5dd](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e9cb5dd8dfdca8f2872eccd37fe26707a0b44dca))


### Miscellaneous Chores

* release 1.11.1 ([c0524b0](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c0524b04abeb82f22d5ba88c81a635887e49108b))
* release 1.12.0 ([17c4e05](https://github.com/vexxhost/ansible-collection-kubernetes/commit/17c4e05e16b52eaac02d69b831855c9c6dc7ed94))
* release 1.7.1 ([c80912b](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c80912bf15c06ef98ecef9315438d3ee64549457))

## [1.11.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.11.1...v1.11.1) (2023-12-15)


### Features

* add capi ([6f5a8f1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6f5a8f149c043e8ad285f34eab0a0e247dd7cb4b))
* add k8s 1.28 support ([#91](https://github.com/vexxhost/ansible-collection-kubernetes/issues/91)) ([6c96168](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6c96168f1ac6e6a09c1059812952684acc011694))
* add k8s cluster upgrade playbook ([#71](https://github.com/vexxhost/ansible-collection-kubernetes/issues/71)) ([e0ea977](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e0ea97787761ac30ba59b5367f364c095c3a58bf))
* add offline installs for capi ([#56](https://github.com/vexxhost/ansible-collection-kubernetes/issues/56)) ([cdf3ddb](https://github.com/vexxhost/ansible-collection-kubernetes/commit/cdf3ddbca0b1da08ee73885de45ac4456d9f2c56))
* adopt to vexxhost.containers ([7a65ec2](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7a65ec29329e62761a6dd3705778b26e3cc29718))
* Allow custom ca certificates for K8s cluster ([b22a38a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/b22a38a29d17f2318d566f7ee0e4b9488fd62440))
* **helm:** add role ([a3e74bc](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a3e74bc086d4352e69820dddf8ea5e1f2dd3a8f2))
* **k8s:** add roles ([#2](https://github.com/vexxhost/ansible-collection-kubernetes/issues/2)) ([7d883be](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7d883be1c411d4eb5a9f43c443f21f37c8390650))
* **role:cilium:** Upgrade cilium version ([e783aad](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e783aad4190a797c3037849f176e07b179aace23))
* Set node selector for CAPI components ([6719b63](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6719b639696c067ad70030dd0c11b8279470b91e))
* support multiple k8s versions ([7b03230](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7b03230dbc29869df921c90fb59c9ce6bd5feab8))
* switch to kube-vip ([#90](https://github.com/vexxhost/ansible-collection-kubernetes/issues/90)) ([551188d](https://github.com/vexxhost/ansible-collection-kubernetes/commit/551188dbd7a5dd2009134a7075f4ba4463375bdb))
* update CAPI release ([faf7048](https://github.com/vexxhost/ansible-collection-kubernetes/commit/faf7048aa167314b850b1b4fff817472d5688b4c))
* upgrade CAPI version to 1.5.1 ([#62](https://github.com/vexxhost/ansible-collection-kubernetes/issues/62)) ([65f8a63](https://github.com/vexxhost/ansible-collection-kubernetes/commit/65f8a63ea06d062334822330f3d958f98d5f7e2a))


### Bug Fixes

* add checksums + linters ([e1956c1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e1956c1d0e32835ff5f9ebb877ec4911459277bc))
* add missing role change ([9a37f6f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/9a37f6fa17a36254a86904876c026fc7ef4dbed6))
* add synchornize workaround ([db81203](https://github.com/vexxhost/ansible-collection-kubernetes/commit/db81203c80ba2e37f0a04054861fa1db8f306558))
* adjust package dependencies for rocky linux ([c698d41](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c698d413591fc10838133e0c4b22e1113ea358f7))
* avoid trailing slash with prefix ([5a3f11e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5a3f11e6bf9601adc03e014aab8857742e1a9e24))
* bump cilium version ([5b12aeb](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5b12aeb647a15b6f83513752897ad449741daca4))
* **containerd:** bump to 100G ([858e977](https://github.com/vexxhost/ansible-collection-kubernetes/commit/858e977e4a8532a5375422f140cb120183ef6648))
* **containerd:** properly forget package ([2bbb2f7](https://github.com/vexxhost/ansible-collection-kubernetes/commit/2bbb2f7eb9c96c48df8cde99d57a2d74fc5f95b8))
* **containerd:** re-add missing containerd_download_unarchive_dest ([74a58af](https://github.com/vexxhost/ansible-collection-kubernetes/commit/74a58afa0616fe6c27c45bd571de7f50473eca52))
* forget packages instead of remove them ([eda79d4](https://github.com/vexxhost/ansible-collection-kubernetes/commit/eda79d4551f3764df0e7747c39a48c3b565a020b))
* Grant write perms to gh token ([6b4aea7](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6b4aea7885b1d31318a597f088e4f1ba456af67d))
* **helm:** install curl-minimal for el9 ([420af8a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/420af8a87b16453c63630ae676dbc56f68db679f))
* idempotence ([3d05147](https://github.com/vexxhost/ansible-collection-kubernetes/commit/3d0514753f2393c16cc0e65bd770855280133978))
* loosen kubernetes.core to above 2.3.2 ([f7ce48f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/f7ce48fa3d61949d9ae9c75f8d1fb6efd7e59733))
* Make a workaround for run_once of token generation ([74040c8](https://github.com/vexxhost/ansible-collection-kubernetes/commit/74040c805a15f62b8cf8a399a6ba8aecaa25f107))
* make kube component versioning consistent ([8d6df7e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8d6df7e82794b9337da12d5fcf46ae865b1d8c44))
* only override if registry isn't default ([3270fdd](https://github.com/vexxhost/ansible-collection-kubernetes/commit/3270fdddaed5d86e8c133dce510939af6154bfbf))
* refactor {atmosphere,kubernetes}_image_repository ([4ffc20b](https://github.com/vexxhost/ansible-collection-kubernetes/commit/4ffc20bd032715c953cca91c32843db9fd70e5d1))
* remove containerd from github workflows ([090d958](https://github.com/vexxhost/ansible-collection-kubernetes/commit/090d958f71535c1d987bd8e0468684cfffd59d8b))
* remove download_artifact from cluster-api verify ([a0cd39c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a0cd39cf6db617807c2342820581ba0520a63ad5))
* remove forget_package molecule ([340d67d](https://github.com/vexxhost/ansible-collection-kubernetes/commit/340d67d82428d36f31dfd6c40d15e8511ff62c72))
* restore symlinks ([7648382](https://github.com/vexxhost/ansible-collection-kubernetes/commit/76483827bd1aef073b280ebce2b573ea3714df14))
* revert distro package dependencies ([761277a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/761277a7478d6978f254ac07ba381ddfab9a6ae1))
* rhel9 ulimit for containerd ([8403e6f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8403e6f8020a371d6d3d0db27269303d6a5d84f8))
* Set default values for imagePullPolicy in kubeadmConfigSpec of CRDs ([ebf9dd1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/ebf9dd100ef133153d1632e786a771440bc0d420))
* tune kube-vip ([#92](https://github.com/vexxhost/ansible-collection-kubernetes/issues/92)) ([a1ea542](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a1ea5426e3ad0bc7d03b7caff5a6656957a867ee))
* Update CAPO version ([#58](https://github.com/vexxhost/ansible-collection-kubernetes/issues/58)) ([c204d44](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c204d448d535d7442e97549d4980d85c429cf22a))
* use kubelet_hostname instead of inventory_hostname_short ([5c08c72](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5c08c72a944c2cc53f1eca09eecf7112b6805a53))
* use SSH ARGs from command line if provided ([39fcd5c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/39fcd5c14ade33f17ae79a942ffcb748689c6724))


### Documentation

* add upgrade docs ([#40](https://github.com/vexxhost/ansible-collection-kubernetes/issues/40)) ([e9cb5dd](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e9cb5dd8dfdca8f2872eccd37fe26707a0b44dca))


### Miscellaneous Chores

* release 1.11.1 ([c0524b0](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c0524b04abeb82f22d5ba88c81a635887e49108b))
* release 1.7.1 ([c80912b](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c80912bf15c06ef98ecef9315438d3ee64549457))

## [1.11.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.7.1...v1.11.1) (2023-11-28)


### Features

* adopt to vexxhost.containers ([7a65ec2](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7a65ec29329e62761a6dd3705778b26e3cc29718))


### Bug Fixes

* Grant write perms to gh token ([6b4aea7](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6b4aea7885b1d31318a597f088e4f1ba456af67d))
* Make a workaround for run_once of token generation ([74040c8](https://github.com/vexxhost/ansible-collection-kubernetes/commit/74040c805a15f62b8cf8a399a6ba8aecaa25f107))
* remove containerd from github workflows ([090d958](https://github.com/vexxhost/ansible-collection-kubernetes/commit/090d958f71535c1d987bd8e0468684cfffd59d8b))
* remove download_artifact from cluster-api verify ([a0cd39c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a0cd39cf6db617807c2342820581ba0520a63ad5))
* remove forget_package molecule ([340d67d](https://github.com/vexxhost/ansible-collection-kubernetes/commit/340d67d82428d36f31dfd6c40d15e8511ff62c72))


### Miscellaneous Chores

* release 1.11.1 ([c0524b0](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c0524b04abeb82f22d5ba88c81a635887e49108b))


## [1.11.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.10.0...v1.11.0) (2023-10-30)


### Features

* Allow custom ca certificates for K8s cluster ([b22a38a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/b22a38a29d17f2318d566f7ee0e4b9488fd62440))

## [1.10.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.9.1...v1.10.0) (2023-10-13)


### Features

* upgrade CAPI version to 1.5.1 ([#62](https://github.com/vexxhost/ansible-collection-kubernetes/issues/62)) ([65f8a63](https://github.com/vexxhost/ansible-collection-kubernetes/commit/65f8a63ea06d062334822330f3d958f98d5f7e2a))

## [1.9.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.9.0...v1.9.1) (2023-09-25)


### Bug Fixes

* Update CAPO version ([#58](https://github.com/vexxhost/ansible-collection-kubernetes/issues/58)) ([c204d44](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c204d448d535d7442e97549d4980d85c429cf22a))


### Documentation

* add upgrade docs ([#40](https://github.com/vexxhost/ansible-collection-kubernetes/issues/40)) ([e9cb5dd](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e9cb5dd8dfdca8f2872eccd37fe26707a0b44dca))

## [1.9.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.8.2...v1.9.0) (2023-09-15)


### Features

* add offline installs for capi ([#56](https://github.com/vexxhost/ansible-collection-kubernetes/issues/56)) ([cdf3ddb](https://github.com/vexxhost/ansible-collection-kubernetes/commit/cdf3ddbca0b1da08ee73885de45ac4456d9f2c56))

## [1.8.2](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.8.1...v1.8.2) (2023-09-06)


### Bug Fixes

* loosen kubernetes.core to above 2.3.2 ([f7ce48f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/f7ce48fa3d61949d9ae9c75f8d1fb6efd7e59733))

## [1.8.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.8.0...v1.8.1) (2023-08-23)


### Bug Fixes

* Set default values for imagePullPolicy in kubeadmConfigSpec of CRDs ([ebf9dd1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/ebf9dd100ef133153d1632e786a771440bc0d420))

## [1.8.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.7.2...v1.8.0) (2023-07-26)


### Features

* Set node selector for CAPI components ([6719b63](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6719b639696c067ad70030dd0c11b8279470b91e))

## [1.7.2](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.7.1...v1.7.2) (2023-07-21)


### Bug Fixes

* use kubelet_hostname instead of inventory_hostname_short ([5c08c72](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5c08c72a944c2cc53f1eca09eecf7112b6805a53))
* use SSH ARGs from command line if provided ([39fcd5c](https://github.com/vexxhost/ansible-collection-kubernetes/commit/39fcd5c14ade33f17ae79a942ffcb748689c6724))

## [1.7.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.7.1...v1.7.1) (2023-07-05)


### Features

* add capi ([6f5a8f1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6f5a8f149c043e8ad285f34eab0a0e247dd7cb4b))
* **helm:** add role ([a3e74bc](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a3e74bc086d4352e69820dddf8ea5e1f2dd3a8f2))
* **k8s:** add roles ([#2](https://github.com/vexxhost/ansible-collection-kubernetes/issues/2)) ([7d883be](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7d883be1c411d4eb5a9f43c443f21f37c8390650))
* **role:cilium:** Upgrade cilium version ([e783aad](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e783aad4190a797c3037849f176e07b179aace23))
* support multiple k8s versions ([7b03230](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7b03230dbc29869df921c90fb59c9ce6bd5feab8))
* update CAPI release ([faf7048](https://github.com/vexxhost/ansible-collection-kubernetes/commit/faf7048aa167314b850b1b4fff817472d5688b4c))


### Bug Fixes

* add checksums + linters ([e1956c1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e1956c1d0e32835ff5f9ebb877ec4911459277bc))
* add synchornize workaround ([db81203](https://github.com/vexxhost/ansible-collection-kubernetes/commit/db81203c80ba2e37f0a04054861fa1db8f306558))
* adjust package dependencies for rocky linux ([c698d41](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c698d413591fc10838133e0c4b22e1113ea358f7))
* avoid trailing slash with prefix ([5a3f11e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5a3f11e6bf9601adc03e014aab8857742e1a9e24))
* bump cilium version ([5b12aeb](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5b12aeb647a15b6f83513752897ad449741daca4))
* **containerd:** bump to 100G ([858e977](https://github.com/vexxhost/ansible-collection-kubernetes/commit/858e977e4a8532a5375422f140cb120183ef6648))
* **containerd:** properly forget package ([2bbb2f7](https://github.com/vexxhost/ansible-collection-kubernetes/commit/2bbb2f7eb9c96c48df8cde99d57a2d74fc5f95b8))
* **containerd:** re-add missing containerd_download_unarchive_dest ([74a58af](https://github.com/vexxhost/ansible-collection-kubernetes/commit/74a58afa0616fe6c27c45bd571de7f50473eca52))
* forget packages instead of remove them ([eda79d4](https://github.com/vexxhost/ansible-collection-kubernetes/commit/eda79d4551f3764df0e7747c39a48c3b565a020b))
* **helm:** install curl-minimal for el9 ([420af8a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/420af8a87b16453c63630ae676dbc56f68db679f))
* idempotence ([3d05147](https://github.com/vexxhost/ansible-collection-kubernetes/commit/3d0514753f2393c16cc0e65bd770855280133978))
* make kube component versioning consistent ([8d6df7e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8d6df7e82794b9337da12d5fcf46ae865b1d8c44))
* only override if registry isn't default ([3270fdd](https://github.com/vexxhost/ansible-collection-kubernetes/commit/3270fdddaed5d86e8c133dce510939af6154bfbf))
* refactor {atmosphere,kubernetes}_image_repository ([4ffc20b](https://github.com/vexxhost/ansible-collection-kubernetes/commit/4ffc20bd032715c953cca91c32843db9fd70e5d1))
* restore symlinks ([7648382](https://github.com/vexxhost/ansible-collection-kubernetes/commit/76483827bd1aef073b280ebce2b573ea3714df14))
* revert distro package dependencies ([761277a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/761277a7478d6978f254ac07ba381ddfab9a6ae1))
* rhel9 ulimit for containerd ([8403e6f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8403e6f8020a371d6d3d0db27269303d6a5d84f8))


### Miscellaneous Chores

* release 1.7.1 ([c80912b](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c80912bf15c06ef98ecef9315438d3ee64549457))

## [1.7.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.7.0...v1.7.1) (2023-07-05)


### Miscellaneous Chores

* release 1.7.1 ([c80912b](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c80912bf15c06ef98ecef9315438d3ee64549457))

## [1.7.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.6.0...v1.7.0) (2023-07-01)


### Features

* update CAPI release ([faf7048](https://github.com/vexxhost/ansible-collection-kubernetes/commit/faf7048aa167314b850b1b4fff817472d5688b4c))


### Bug Fixes

* add checksums + linters ([e1956c1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e1956c1d0e32835ff5f9ebb877ec4911459277bc))

## [1.6.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.5.1...v1.6.0) (2023-06-22)


### Features

* **role:cilium:** Upgrade cilium version ([e783aad](https://github.com/vexxhost/ansible-collection-kubernetes/commit/e783aad4190a797c3037849f176e07b179aace23))


### Bug Fixes

* **containerd:** properly forget package ([2bbb2f7](https://github.com/vexxhost/ansible-collection-kubernetes/commit/2bbb2f7eb9c96c48df8cde99d57a2d74fc5f95b8))

## [1.5.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.5.0...v1.5.1) (2023-04-26)


### Bug Fixes

* **containerd:** bump to 100G ([858e977](https://github.com/vexxhost/ansible-collection-kubernetes/commit/858e977e4a8532a5375422f140cb120183ef6648))

## [1.5.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.4.0...v1.5.0) (2023-04-25)


### Features

* add capi ([6f5a8f1](https://github.com/vexxhost/ansible-collection-kubernetes/commit/6f5a8f149c043e8ad285f34eab0a0e247dd7cb4b))

## [1.3.3](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.3.2...v1.3.3) (2023-03-28)


### Bug Fixes

* avoid trailing slash with prefix ([5a3f11e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5a3f11e6bf9601adc03e014aab8857742e1a9e24))

## [1.3.2](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.3.1...v1.3.2) (2023-03-28)


### Bug Fixes

* only override if registry isn't default ([3270fdd](https://github.com/vexxhost/ansible-collection-kubernetes/commit/3270fdddaed5d86e8c133dce510939af6154bfbf))

## [1.3.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.3.0...v1.3.1) (2023-03-28)


### Bug Fixes

* adjust package dependencies for rocky linux ([c698d41](https://github.com/vexxhost/ansible-collection-kubernetes/commit/c698d413591fc10838133e0c4b22e1113ea358f7))
* bump cilium version ([5b12aeb](https://github.com/vexxhost/ansible-collection-kubernetes/commit/5b12aeb647a15b6f83513752897ad449741daca4))
* make kube component versioning consistent ([8d6df7e](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8d6df7e82794b9337da12d5fcf46ae865b1d8c44))
* refactor {atmosphere,kubernetes}_image_repository ([4ffc20b](https://github.com/vexxhost/ansible-collection-kubernetes/commit/4ffc20bd032715c953cca91c32843db9fd70e5d1))
* restore symlinks ([7648382](https://github.com/vexxhost/ansible-collection-kubernetes/commit/76483827bd1aef073b280ebce2b573ea3714df14))
* revert distro package dependencies ([761277a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/761277a7478d6978f254ac07ba381ddfab9a6ae1))
* rhel9 ulimit for containerd ([8403e6f](https://github.com/vexxhost/ansible-collection-kubernetes/commit/8403e6f8020a371d6d3d0db27269303d6a5d84f8))

## [1.3.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.2.1...v1.3.0) (2023-03-21)


### Features

* support multiple k8s versions ([7b03230](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7b03230dbc29869df921c90fb59c9ce6bd5feab8))


### Bug Fixes

* add synchornize workaround ([db81203](https://github.com/vexxhost/ansible-collection-kubernetes/commit/db81203c80ba2e37f0a04054861fa1db8f306558))

## [1.2.1](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.2.0...v1.2.1) (2023-03-21)


### Bug Fixes

* forget packages instead of remove them ([eda79d4](https://github.com/vexxhost/ansible-collection-kubernetes/commit/eda79d4551f3764df0e7747c39a48c3b565a020b))

## [1.2.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.1.0...v1.2.0) (2023-03-19)


### Features

* **k8s:** add roles ([#2](https://github.com/vexxhost/ansible-collection-kubernetes/issues/2)) ([7d883be](https://github.com/vexxhost/ansible-collection-kubernetes/commit/7d883be1c411d4eb5a9f43c443f21f37c8390650))

## [1.1.0](https://github.com/vexxhost/ansible-collection-kubernetes/compare/v1.0.0...v1.1.0) (2023-03-18)


### Features

* **helm:** add role ([a3e74bc](https://github.com/vexxhost/ansible-collection-kubernetes/commit/a3e74bc086d4352e69820dddf8ea5e1f2dd3a8f2))


### Bug Fixes

* **containerd:** re-add missing containerd_download_unarchive_dest ([74a58af](https://github.com/vexxhost/ansible-collection-kubernetes/commit/74a58afa0616fe6c27c45bd571de7f50473eca52))
* **helm:** install curl-minimal for el9 ([420af8a](https://github.com/vexxhost/ansible-collection-kubernetes/commit/420af8a87b16453c63630ae676dbc56f68db679f))
* idempotence ([3d05147](https://github.com/vexxhost/ansible-collection-kubernetes/commit/3d0514753f2393c16cc0e65bd770855280133978))

## Changelog
