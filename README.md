# kubernetes_practice — production-shaped Kubernetes, taught by manifests

Learn Kubernetes by applying tested, production-shaped manifests: a tiny stdlib HTTP app (`app/`) deployed with resource limits, probes, a hardened securityContext, PDB + HPA, Kustomize overlays so **dev and prod differ by values, not structure** — plus advanced manifests (NetworkPolicy, RBAC, Jobs/CronJobs, StatefulSet+PVC, cert-manager TLS, ArgoCD GitOps, Argo Rollouts canary), a **Helm chart** alternative, and 8 real-world drills in [`scenarios/`](scenarios/README.md). Framework guide: [`docs/FRAMEWORKS.md`](docs/FRAMEWORKS.md).

## Quick start
```bash
# Render/validate everywhere (no cluster needed):
kubectl kustomize k8s/base
kubectl kustomize k8s/overlays/dev
# Local cluster:
kind create cluster --config kind/config.yaml --name practice
docker build -t kubernetes-practice-web:latest app
kind load docker-image kubernetes-practice-web:latest --name practice
kubectl apply -k k8s/overlays/dev
kubectl port-forward svc/web -n practice-dev 8080:80   # curl localhost:8080/healthz
```

## Tests & benchmarks
```bash
pip install -r requirements-dev.txt
ruff check . && python -m pytest -q     # 9 tests: manifest contract + app probes + kustomize renders + BDD
python benchmarks/bench.py
```

## Benchmark results (measured — [BENCHMARKS.md](BENCHMARKS.md))
| What | Before | After |
|---|---|---|
| Manifests | 0 (title-only repo) | **8 base + 15 advanced objects** + Helm chart (5 rendered kinds) |
| `kubectl kustomize k8s/base` render | — | **0.076 s** |
| Overlay renders | — | dev + prod both pass (CI + tests) |
| Tests | 0 | **12 passing** (incl. helm lint/template + advanced-manifest contracts) |

## What improved — X improved Y by doing Z
| X (before) | Improved Y (after) | By doing Z |
|---|---|---|
| Empty repo | Deployable, hardened workload | Base manifests with limits/probes/securityContext/PDB/HPA + stdlib app whose `/healthz`/`/readyz` the probes actually hit (contract-tested) |
| Copy-paste dev/prod YAML divergence risk | One base, two overlays | Kustomize base + dev/prod overlays (namespace/replicas/tag patches only) |
| "Looks right" YAML | Machine-checked manifests | pytest contract tests assert every knob; CI renders all overlays + builds image |
| Real secret accidentally committed (typical beginner accident) | Placeholder-only secret | `stringData` clearly fake + a test asserting it stays fake; real path documented (External Secrets) |

## Architecture
```mermaid
flowchart LR
  ING["Ingress<br/>practice.local"] --> SVC["Service<br/>ClusterIP :80"]
  SVC --> DEP["Deployment web (2–6 via HPA)<br/>probes /readyz /healthz · limits · non-root"]
  CM["ConfigMap<br/>GREETING/VERSION"] -.-> DEP
  PDB["PodDisruptionBudget<br/>minAvailable 1"] -.-> DEP
  OV["overlays dev/prod"] -.->|"values only"| DEP
```

## Deployment
This repo *is* the deployment config: `kubectl apply -k k8s/overlays/prod` against any conformant cluster (kind for local, cloud GKE/EKS/AKS otherwise). Replace `practice.local` host + image tag with your registry/DNS, add cert-manager TLS and default-deny NetworkPolicies before public exposure (see [SECURITY.md](SECURITY.md)). The app image also runs standalone via Docker for debugging.

## Docs & license
[AUDIT.md](AUDIT.md) · [BENCHMARKS.md](BENCHMARKS.md) · [SECURITY.md](SECURITY.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [CHANGELOG.md](CHANGELOG.md)
License: **GPL-3.0-or-later** (see [LICENSE](LICENSE)).
