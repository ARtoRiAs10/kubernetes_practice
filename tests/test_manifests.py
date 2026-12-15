"""Manifest contract tests: every production-grade knob the practice teaches is asserted."""
import subprocess

import pytest
import yaml


def load_all(path="k8s/base/all.yaml"):
    return [d for d in yaml.safe_load_all(Path(path).read_text()) if d]


def by_kind(docs, kind):
    return [d for d in docs if d["kind"] == kind]


@pytest.fixture(scope="module")
def docs():
    return load_all()


def test_all_core_objects_present(docs):
    kinds = {d["kind"] for d in docs}
    assert {"Namespace", "ConfigMap", "Secret", "Deployment", "Service",
            "Ingress", "PodDisruptionBudget", "HorizontalPodAutoscaler"} <= kinds

def test_deployment_security_and_probes(docs):
    dep = by_kind(docs, "Deployment")[0]
    c = dep["spec"]["template"]["spec"]["containers"][0]
    sc = c["securityContext"]
    assert sc["runAsNonRoot"] and not sc["allowPrivilegeEscalation"] and sc["readOnlyRootFilesystem"]
    assert c["resources"]["limits"]["cpu"] and c["resources"]["requests"]["memory"]
    assert c["readinessProbe"]["httpGet"]["path"] == "/readyz"
    assert c["livenessProbe"]["httpGet"]["path"] == "/healthz"
    assert dep["spec"]["replicas"] >= 2

def test_service_and_pdb_and_hpa_wiring(docs):
    svc = by_kind(docs, "Service")[0]
    assert svc["spec"]["ports"][0]["targetPort"] == 8080
    pdb = by_kind(docs, "PodDisruptionBudget")[0]
    assert pdb["spec"]["minAvailable"] == 1 and pdb["spec"]["selector"]["matchLabels"] == {"app": "web"}
    hpa = by_kind(docs, "HorizontalPodAutoscaler")[0]
    assert hpa["spec"]["minReplicas"] < hpa["spec"]["maxReplicas"]

def test_secret_is_placeholder_only(docs):
    sec = by_kind(docs, "Secret")[0]
    assert "change-me" in sec["stringData"]["DEMO_TOKEN"]  # practice placeholder, never a real secret

def test_kustomize_overlays_render():
    for overlay in ("base", "overlays/dev", "overlays/prod"):
        out = subprocess.run(["kubectl", "kustomize", f"k8s/{overlay}"], capture_output=True, text=True, check=False)
        assert out.returncode == 0, (overlay, out.stderr)
        kinds = {d["kind"] for d in yaml.safe_load_all(out.stdout) if d}
        assert "Deployment" in kinds
from pathlib import Path


# --- expansion pass: advanced objects + Helm chart ---
def test_advanced_manifests_parse_and_cover_topics():
    import glob
    kinds = set()
    for path in glob.glob("k8s/advanced/*.yaml"):
        for d in yaml.safe_load_all(Path(path).read_text()):
            if d:
                kinds.add(d["kind"])
    assert {"NetworkPolicy", "ServiceAccount", "Role", "RoleBinding",
            "Job", "CronJob", "StatefulSet", "PersistentVolumeClaim"} <= kinds
    # CRD-based kinds (cert-manager / Argo) parse too:
    assert {"Issuer", "Certificate", "Application", "Rollout"} <= kinds


def test_network_policy_default_deny_and_rbac_least_privilege():
    docs = load_all("k8s/advanced/network-policy.yaml")
    types = {tuple(p["spec"]["policyTypes"]) for p in docs}
    assert ("Ingress", "Egress") in types  # default-deny both ways
    rbac = load_all("k8s/advanced/service-account-rbac.yaml")
    role = by_kind(rbac, "Role")[0]
    assert role["rules"][0]["resources"] == ["configmaps"]
    assert role["rules"][0]["verbs"] == ["get", "list"]  # read-only, one resource


def test_helm_chart_lints_and_renders():
    import shutil, subprocess
    if shutil.which("helm") is None:
        pytest.skip("helm not installed")
    lint = subprocess.run(["helm", "lint", "helm/web"], capture_output=True, text=True, check=False)
    assert lint.returncode == 0, lint.stderr + lint.stdout
    out = subprocess.run(["helm", "template", "test", "helm/web"], capture_output=True, text=True, check=False)
    assert out.returncode == 0, out.stderr
    kinds = {d["kind"] for d in yaml.safe_load_all(out.stdout) if d}
    assert {"Deployment", "Service", "ConfigMap", "Ingress", "HorizontalPodAutoscaler"} <= kinds
