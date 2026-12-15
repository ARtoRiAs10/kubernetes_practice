# Contributing

```bash
pip install -r requirements-dev.txt
ruff check . && python -m pytest -q
kubectl kustomize k8s/base >/dev/null && kubectl kustomize k8s/overlays/dev >/dev/null && kubectl kustomize k8s/overlays/prod >/dev/null
python benchmarks/bench.py
# local cluster (optional):
kind create cluster --config kind/config.yaml --name practice
docker build -t kubernetes-practice-web:latest app && kind load docker-image kubernetes-practice-web:latest --name practice
kubectl apply -k k8s/overlays/dev && kubectl port-forward svc/web -n practice-dev 8080:80
```

Rules: keep dev/prod as overlays (never fork the base), every manifest change gets a contract test, secrets stay placeholders. GPL-3.0-or-later.
