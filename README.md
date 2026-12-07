# orders-api — Production Incident Response

## Overview

This repository provides an incident analysis and remediation plan for a Kubernetes-hosted service experiencing HTTP 502 errors, container restarts and an incomplete deployment following an application upgrade from 1.8.2 to 1.9.0.

## Incident Findings

- Incorrect Service target port.
- Incorrect readiness and liveness probes.
- Insufficient memory allocation causing OOM kills.
- Potential CPU throttling.
- Availability risks during rolling updates.
- Plaintext database credentials.

## Deliverables

| File | Description |
|---|---|
| incident_analysis.md | Root causes, supporting evidence and diagnostic commands |
| solution/deployment-and-service.yaml | Corrected Kubernetes manifests |
| runbook.md | Validation, rollout and rollback procedures |
| AI_USAGE.md | AI-assisted development and verification |
| observability.md | Monitoring, SLO alerting and preventive checks |
| validate.py | Automated manifest validation |
| requirements.txt | Python dependencies |
| stretch.md | AI-assisted triage and resilience testing designs |

## Running the Validator

Prerequisite: Python 3.

From the repository root, run:

```bash
python3 -m venv .venv && source .venv/bin/activate && python3 -m pip install -r requirements.txt && python3 validate.py
```

Expected output:

```text
Validation PASSED: all manifest checks successful.
```

## Validation Tests

The following configurations were tested locally:

| Test | Expected result |
|---|---|
| Corrected manifest | Pass |
| Incorrect Service target port | Fail |
| Incorrect readiness probe | Fail |
| Unsafe rolling update strategy | Fail |

The corrected configuration was restored after negative testing.

## Assumptions

- The application listens on port 8080.
- The documented health endpoints accurately represent application behaviour.
- The required Secret is securely provisioned before deployment.
- Sufficient cluster capacity exists for an additional replica.
- Proposed resource allocations require workload validation.
- Rollback requires application and database compatibility verification.

## Limitations

- No live Kubernetes cluster was accessed.
- Validation was performed locally.
- The validator is application-specific and does not provide full Kubernetes schema validation.
- Resilience testing and AI-assisted triage are documented designs, not executed implementations.

## Future Improvements

- Execute integration and resilience tests using an isolated Kind cluster.
- Integrate manifest validation into a GitHub Actions pipeline.
- Implement Prometheus alerting rules.
- Validate resource allocations through load testing.
- Implement the approval-gated AI triage workflow.

## Time Spent

[Enter actual time spent completing the assessment.]

## AI Usage

ChatGPT assisted with incident analysis, remediation and documentation. See AI_USAGE.md for verification details.
