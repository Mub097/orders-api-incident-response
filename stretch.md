# Stretch Requirements — orders-api

## 1. AI-Assisted Incident Triage

### Proposed Workflow

1. Collect Kubernetes events, application logs, resource metrics and deployment diffs.
2. Remove credentials and sensitive information from collected data.
3. Pass sanitized evidence to the AI assistant.
4. Generate ranked hypotheses with supporting evidence.
5. Recommend read-only diagnostic commands.
6. Generate a proposed remediation or rollback plan.
7. Validate the proposed changes using automated checks.
8. Obtain explicit human approval.
9. Execute approved changes and monitor recovery.

### Example Incident Analysis Output

| Priority | Hypothesis | Evidence | Confidence |
|---|---|---|---|
| P1 | Incorrect Service target port | Evidence B, D | High |
| P1 | Insufficient memory allocation | Evidence A, C, D | High |
| P1 | Incorrect readiness probe | Evidence A, C, D | High |
| P2 | Dependency-sensitive liveness probe | Evidence A, D | High |
| P2 | CPU throttling | Evidence A, C | Unconfirmed |

### Security and Operational Safeguards

- Assign read-only Kubernetes RBAC permissions to the evidence collector.
- Prevent AI access to Kubernetes Secrets.
- Treat application logs as untrusted data to prevent prompt injection.
- Validate generated commands against an approved command allowlist.
- Require human approval before any production write operation.
- Execute approved changes through a separate, authorized deployment pipeline.
- Maintain an audit trail of recommendations, approvals and executed changes.

## 2. Resilience Testing

### Scenario: PostgreSQL Dependency Warm-up

**Objective:** Verify that temporary dependency unavailability does not cause unnecessary application restarts.

### Test Environment

Use an isolated local Kubernetes cluster, such as Kind or Minikube, with a mock application and PostgreSQL dependency.

Do not connect the test environment to production databases, ingress or customer traffic.

### Test Procedure

1. Deploy the application using the corrected health probes.
2. Confirm all replicas are ready.
3. Simulate temporary PostgreSQL unavailability.
4. Observe readiness, liveness, restart counts and Service endpoints.
5. Restore PostgreSQL connectivity.
6. Confirm application recovery.

### Expected Results

| Condition | Expected behaviour |
|---|---|
| PostgreSQL unavailable | `/ready` returns 503 |
| Application process remains healthy | `/live` returns 200 |
| Readiness probe fails | Affected pods stop receiving new Service traffic |
| Liveness probe succeeds | No unnecessary container restarts |
| PostgreSQL recovers | `/ready` returns 200 |
| Readiness restored | Pods automatically become eligible for traffic |

### Pass Criteria

- No increase in container restart count.
- Unready pods are excluded from ready Service endpoints.
- Pods recover automatically when PostgreSQL becomes available.
- No manual pod deletion is required.

### Limitations

This is a proposed resilience test design and has not been executed against a Kubernetes cluster. The AI-assisted triage workflow is also a proposed architecture, not a deployed implementation.
