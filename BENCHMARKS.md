# Benchmarks — kubernetes_practice

Reproduce: `python benchmarks/bench.py` (needs kubectl for the kustomize line; YAML lines always run).

| What was measured | Result |
|---|---|
| Base manifests in `k8s/base/all.yaml` | **8 objects**: Namespace, ConfigMap, Secret, Deployment, Service, Ingress, PDB, HPA |
| YAML parse ×100 (whole base file) | 1.05 s → ~10 ms/parse locally |
| `kubectl kustomize k8s/base` (client-side render) | **0.076 s** → 8 objects, 1 Deployment |
| Overlay renders (dev/prod) | both succeed (asserted in tests + CI) |

Before: repo had a title-only README (0 manifests, nothing to render/validate).
Improvement: from unverifiable prose to **machine-checked manifests** — 9 tests assert
every production knob (limits, probes, non-root securityContext, PDB/HPA wiring,
placeholder-only secret) and that base/dev/prod all render via kustomize.
Note: no cluster was available here, so `kubectl apply --dry-run=client` schema
validation against a live API server was not run — client render + structural
tests are the recorded gates (see AUDIT.md).
