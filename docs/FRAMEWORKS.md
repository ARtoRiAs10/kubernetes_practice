# Frameworks covered in this repo (and when to use each)

| Framework | Where here | Use it when |
|---|---|---|
| **Raw manifests + Kustomize** | `k8s/base`, `k8s/overlays/*` | Variants are mostly values (replicas/tag/namespace); team owns everything; zero tooling beyond kubectl |
| **Helm** | `helm/web/` | Publishing/versioning a reusable chart for other teams; templating loops/conditionals; `helm lint/template` in CI |
| **ArgoCD (GitOps)** | `k8s/advanced/argocd-application.yaml` | Git is the source of truth; automated sync/self-heal/audit; multi-cluster promotion |
| **Argo Rollouts** | `k8s/advanced/rollouts-canary.yaml` | Progressive delivery: canary/blue-green with analysis gates + auto-rollback beyond plain Deployment rollouts |
| **cert-manager** | `k8s/advanced/cert-manager.yaml` | Automatic TLS issuance/renewal (ACME in real life; self-signed here) |
| **kind** | `kind/config.yaml` | Local, throwaway clusters for drills (scenarios/README.md) |

Deliberately not bundled (need operators/cloud accounts): service meshes
(Istio/Linkerd), Crossplane control planes, Velero backups — noted as next steps
in scenarios, with the manifest shapes shown where a CRD exists.
