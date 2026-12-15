"""Benchmarks — manifest render + validation cost (the 'what was done' numbers).
Run: python benchmarks/bench.py  (needs kubectl for kustomize lines; skips gracefully)."""
import subprocess
import time
from pathlib import Path

import yaml

root = Path(__file__).resolve().parents[1]
docs = [d for d in yaml.safe_load_all(Path(root / "k8s/base/all.yaml").read_text()) if d]
kinds = [d["kind"] for d in docs]
print(f"base manifests: {len(docs)} objects -> {sorted(set(kinds))}")
import glob as _g
adv = [d for f in sorted(_g.glob(str(root / "k8s/advanced/*.yaml"))) for d in yaml.safe_load_all(Path(f).read_text()) if d]
print(f"advanced manifests: {len(adv)} objects -> {sorted({d['kind'] for d in adv})}")
t0 = time.perf_counter()
for _ in range(100):
    list(yaml.safe_load_all(Path(root / "k8s/base/all.yaml").read_text()))
print(f"yaml parse x100: {(time.perf_counter()-t0):.3f}s")
try:
    t0 = time.perf_counter()
    out = subprocess.run(["kubectl", "kustomize", "k8s/base"], cwd=root, capture_output=True, text=True, check=True)
    rendered = [d for d in yaml.safe_load_all(out.stdout) if d]
    print(f"kubectl kustomize base: {time.perf_counter()-t0:.3f}s -> {len(rendered)} objects "
          f"({sum(1 for d in rendered if d['kind']=='Deployment')} Deployment)")
except (OSError, subprocess.CalledProcessError, yaml.YAMLError) as e:
    print(f"kustomize skipped: {e}")
