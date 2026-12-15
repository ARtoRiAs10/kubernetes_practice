# Real-world use-case scenarios (run these on your kind/cloud cluster)

Each scenario maps to files in this repo. Commands assume the quick-start in the
root README (kind cluster `practice`, image loaded). Record before/after in your
own notes — these are practice drills, not production runbooks.

## 1. Rolling update + automatic rollback
```bash
kubectl apply -k k8s/overlays/dev
kubectl set image deployment/web web=kubernetes-practice-web:2.0.0 -n practice-dev  # build/tag 2.0.0 first
kubectl rollout status deployment/web -n practice-dev
kubectl rollout undo deployment/web -n practice-dev   # rollback drill — this is the point of the exercise
```
Teaches: revisionHistory, probes gating rollout (a bad image whose /readyz fails never fully rolls out).

## 2. Canary release with Argo Rollouts (framework alternative to Deployment)
Requires Argo Rollouts CRDs (`kubectl apply` the rollouts installer). Apply
`k8s/advanced/rollouts-canary.yaml`: 20% of traffic → 60s pause → 100%.
Compare with scenario 1: same app, progressive-delivery instead of all-at-once.

## 3. Autoscaling under load
```bash
kubectl apply -k k8s/overlays/prod   # HPA 2..6 @ CPU 70%
kubectl run loadgen --rm -i --tty --image=busybox:1.36 --restart=Never -- \
  sh -c "while true; do wget -qO- http://web:80/ >/dev/null; done" -n practice-prod &
kubectl get hpa -n practice-prod -w   # watch replicas climb, then scale back down
```
Teaches: requests as HPA denominators, PDB keeping minAvailable during churn.

## 4. GitOps promotion dev → prod (ArgoCD)
Install ArgoCD, then `kubectl apply -f k8s/advanced/argocd-application.yaml`.
Change only `k8s/overlays/prod` (image tag/replicas) in git → ArgoCD syncs with
selfHeal/prune. Manual `kubectl edit` on the cluster gets reverted — that's GitOps.

## 5. TLS with cert-manager
Install cert-manager, apply `k8s/advanced/cert-manager.yaml`, point Ingress
`practice.local` DNS/hosts to the cluster, add `tls:` block referencing secret
`practice-tls`. Teaches issuer→certificate→secret→ingress chain (self-signed here;
swap Issuer for clusterIssuer + ACME in real life).

## 6. Nightly jobs & data workloads
`k8s/advanced/job-and-cronjob.yaml`: one-off migration Job (backoffLimit=2) and a
3am CronJob cleanup. `statefulset-and-pvc.yaml`: per-pod storage + stable DNS —
the shape databases need (real life: use a managed DB or operator, e.g. CloudNativePG).

## 7. Zero-trust-ish pod networking
Apply `k8s/advanced/network-policy.yaml` *after* installing a policy-capable CNI
(kindnet in kind enforces NP only partially — use a kind config with a real CNI
for this drill): default-deny, then allow only ingress :8080. Verify other
namespace pods can no longer reach the app.

## 8. Helm vs Kustomize (same app, two frameworks)
```bash
helm lint helm/web && helm template test helm/web     # values-driven rendering (this repo)
kubectl kustomize k8s/overlays/prod                   # overlay-driven (also this repo)
```
Pick Kustomize for in-repo environment variants; Helm when consuming/publishing
versioned charts for other teams. See `../docs/FRAMEWORKS.md`.
