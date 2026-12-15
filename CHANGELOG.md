# Changelog

## 1.0.0
- Created from the name: stdlib HTTP app + production-shaped base manifests (Namespace/ConfigMap/Secret/Deployment/Service/Ingress/PDB/HPA), Kustomize dev/prod overlays, kind config.
- Tests: 9 (manifest contract + app probe endpoints + kustomize renders + BDD). Bench: kustomize base render 0.076s.
- CI validates manifests and builds the app image on every PR. GPL-3.0-or-later.
