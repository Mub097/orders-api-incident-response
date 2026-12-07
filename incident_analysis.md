# Incident Analysis — orders-api

## 1. Incident Summary

- **Service:** orders-api
- **Namespace:** production
- **Recent change:** Image upgraded from 1.8.2 to 1.9.0
- **Expected replicas:** 3
- **Ready replicas:** 1
- **Impact:** Intermittent HTTP 502 responses, container restarts and incomplete rollout.

## 2. Root Causes

| Issue | Evidence | Impact |
|---|---|---|
| Incorrect Service target port | Evidence B, D: Service targets 8081 while application listens on 8080. | Connection refused and HTTP 502 errors. |
| Incorrect readiness probe | Evidence A, C, D: `/health` returns 404. | New pods cannot become ready. |
| Incorrect liveness probe | Evidence A, C, D: `/ready` returns 503 during database warm-up. | Risk of unnecessary container restarts. |
| Insufficient memory allocation | Evidence A, C, D: 128Mi limit, OOMKilled and exit code 137. | Container termination and restart. |

## 3. Additional Operational and Security Risks

- CPU utilization is close to the configured limit of 100m. CPU throttling requires further verification.
- Rolling update strategy allows one unavailable replica without creating an additional replica first.
- Missing startup probe leaves the application vulnerable to premature liveness checks during initialization.
- Database credentials are embedded in plaintext.

## 4. Observed Symptoms

- Intermittent HTTP 502 responses.
- CrashLoopBackOff and container restarts.
- Failed readiness and liveness checks.
- Only one of three replicas ready.

## 5. Initial Diagnostic Commands

```bash
kubectl config current-context

kubectl -n production get deployment orders-api

kubectl -n production get pods -l app=orders-api

kubectl -n production get rs -l app=orders-api

kubectl -n production describe pod orders-api-76f4b7d8d4-hd9mw

kubectl -n production logs orders-api-76f4b7d8d4-hd9mw --previous

kubectl -n production top pods -l app=orders-api

kubectl -n production get events --sort-by=.lastTimestamp

kubectl -n production describe service orders-api

kubectl -n production get endpointslices -l kubernetes.io/service-name=orders-api -o wide

kubectl -n production rollout history deployment/orders-api
```

## 6. Assumptions and Pre-change Verification

- Verify that both application versions listen on port 8080 and support the documented health endpoints.
- Confirm PostgreSQL connectivity and readiness behaviour.
- Review historical CPU and memory consumption before finalizing resource allocation.
- Verify sufficient cluster capacity for an additional replica.
- Confirm the required database Secret is securely provisioned.
- Verify database migration compatibility before rolling back to version 1.8.2.
- Investigate why some requests succeed despite the Service port mismatch.

## 7. Remediation Priorities

1. Protect the remaining healthy replica.
2. Correct Service traffic routing.
3. Correct health probes and resource allocation.
4. Replace plaintext credentials with a Secret reference.
5. Implement an availability-focused rolling update.
6. Validate recovery and monitor customer-facing error rates.
