# Security & OWASP checklist (infrastructure)

Report via GitHub Security Advisories.

| OWASP 2021 / CIS-K8s flavour | Control in these manifests |
|---|---|
| A05 Misconfiguration | Hardened pod securityContext (non-root UID 1000, readOnlyRootFilesystem, allowPrivilegeEscalation=false, drop ALL), resource requests+limits on every container, namespace isolation (`practice`), imagePullPolicy explicit. |
| A02 Crypto/secrets | Secret is a labelled placeholder; guidance: External Secrets Operator / sealed-secrets / cloud KMS-backed stores. Never commit real `stringData`. |
| A04 Insecure design | PDB guarantees availability during voluntary disruptions; HPA bounds blast radius/cost; liveness vs readiness probes correctly separated (restart vs traffic gating). |
| A06 Components | App image is stdlib-only Python 3.12-slim (nothing to patch); Dependabot for pip/actions. Pin images by digest for real deployments. |
| A07 AuthN/AuthZ | Ingress has no auth in this practice setup — put the real Ingress behind your cloud/API-gateway auth and TLS (cert-manager) before any public exposure. |
| Network | Default-deny NetworkPolicy is the recommended next step (documented in README roadmap); workloads currently rely on namespace + Service scoping only. |
