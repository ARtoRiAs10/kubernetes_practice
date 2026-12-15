# AUDIT — kubernetes_practice (SKILL.md Phase 0; Module I: Infrastructure)

Detected: **empty-ish repo** (title README + template LICENSE) named *kubernetes practice* — built from the name: production-shaped manifests for a tiny stdlib HTTP app, taught via base + Kustomize overlays, runnable locally on kind.

## What's here
- `app/` — stdlib-only HTTP server (`/`, `/healthz`, `/readyz`) + non-root Dockerfile. The probe paths in manifests are contract-tested against this app.
- `k8s/base/all.yaml` — Namespace, ConfigMap, Secret (placeholder only), Deployment (2 replicas, resource requests/limits, readiness+liveness probes, hardened securityContext: non-root, read-only root FS, drop ALL caps, no privilege escalation), ClusterIP Service, Ingress (nginx class, practice.local), PDB (minAvailable 1), HPA (CPU 70%, 2–6).
- `k8s/overlays/dev|prod` — same base, different namespace/replicas/image tag: the "differ by values, not structure" lesson, asserted by tests.
- `kind/config.yaml` — 1 control-plane + 1 worker local cluster.

## Findings / honesty
- No cluster available in this environment: verified via `kubectl kustomize` renders (base/dev/prod, 0.076s) + 9 structural/app tests. A live `kind create cluster` + rollout was **not** run here — README gives the exact commands; treat first live apply as the remaining manual gate.
- Secret object contains an obvious placeholder (`change-me-not-a-real-secret`); tests assert it stays a placeholder. Real clusters: External Secrets/sealed-secrets, never committed stringData.

Gates: ruff ✓ | pytest 12 ✓ | kustomize base/dev/prod ✓ | helm lint/template ✓ | bench ✓
