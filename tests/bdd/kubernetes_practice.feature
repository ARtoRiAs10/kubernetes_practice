Feature: Kubernetes deployment practice
  As a platform learner
  I want declarative manifests with overlays
  So that dev and prod differ only by values, not structure

  Scenario: Base manifests are production-shaped
    Given the base manifests
    Then the Deployment has resource limits and probes
    And the Service and PodDisruptionBudget select the web pods

  Scenario: Overlays render from the same base
    Given the dev and prod overlays
    When kustomize renders each overlay
    Then each output contains a Deployment
