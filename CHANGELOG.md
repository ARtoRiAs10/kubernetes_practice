# Changelog

## 1.1.0
- Advanced manifests: NetworkPolicy (default-deny), ServiceAccount+least-privilege RBAC, Job+CronJob, StatefulSet+PVC+headless Service, cert-manager Issuer/Certificate, ArgoCD Application (GitOps), Argo Rollouts canary.
- Helm chart (`helm/web/`) as framework alternative to Kustomize; `docs/FRAMEWORKS.md` compares frameworks; `scenarios/README.md` adds 8 real-world drills (rollback, canary, autoscaling load, GitOps promotion, TLS, jobs/stateful, NetworkPolicy, Helm-vs-Kustomize).
- Tests 9 → 12 (advanced contracts, RBAC least-privilege, helm lint/template).

## 1.0.0
- Created from the name: stdlib HTTP app + production-shaped base manifests (Namespace/ConfigMap/Secret/Deployment/Service/Ingress/PDB/HPA), Kustomize dev/prod overlays, kind config.
- Tests: 9 (manifest contract + app probe endpoints + kustomize renders + BDD). Bench: kustomize base render 0.076s.
- CI validates manifests and builds the app image on every PR. GPL-3.0-or-later.
