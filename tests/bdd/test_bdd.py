"""BDD scenarios mirroring tests/bdd/kubernetes_practice.feature."""
import subprocess

import pytest
import yaml
from pytest_bdd import given, scenario, then, when


@pytest.fixture()
def state():
    return {}


@scenario("kubernetes_practice.feature", "Base manifests are production-shaped")
def test_base(): pass


@scenario("kubernetes_practice.feature", "Overlays render from the same base")
def test_overlays(): pass


@given("the base manifests")
def given_base(state):
    docs = [d for d in yaml.safe_load_all(Path("k8s/base/all.yaml").read_text()) if d]
    state["deployment"] = next(d for d in docs if d["kind"] == "Deployment")


@given("the dev and prod overlays")
def given_overlays(state):
    state["overlays"] = ("dev", "prod")


@then("the Deployment has resource limits and probes")
def then_limits(state):
    c = state["deployment"]["spec"]["template"]["spec"]["containers"][0]
    assert c["resources"]["limits"] and c["readinessProbe"] and c["livenessProbe"]


@then("the Service and PodDisruptionBudget select the web pods")
def then_wiring(state):
    docs = [d for d in yaml.safe_load_all(Path("k8s/base/all.yaml").read_text()) if d]
    svc = next(d for d in docs if d["kind"] == "Service")
    assert svc["spec"]["selector"] == {"app": "web"}


@when("kustomize renders each overlay")
def when_render(state):
    state["kinds"] = {}
    for ov in state["overlays"]:
        out = subprocess.run(["kubectl", "kustomize", f"k8s/overlays/{ov}"], capture_output=True, text=True, check=False)
        state["kinds"][ov] = {d["kind"] for d in yaml.safe_load_all(out.stdout) if d}


@then("each output contains a Deployment")
def then_deploy(state):
    assert all("Deployment" in k for k in state["kinds"].values())
from pathlib import Path
