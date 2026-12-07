# AI Usage and Verification

## 1. AI Tool Used

OpenAI ChatGPT was used as an assistant for incident analysis, Kubernetes remediation and operational documentation.

## 2. Interaction Summary

AI was used to:

- Analyze the supplied Kubernetes manifests, events, metrics and application logs.
- Identify root causes and distinguish them from symptoms.
- Generate corrected Kubernetes manifests.
- Develop a safe validation, rollout and rollback procedure.

## 3. Accepted and Modified Recommendations

| Recommendation | Decision | Reason |
|---|---|---|
| Correct Service target port | Accepted | Application listens on port 8080. |
| Separate readiness and liveness probes | Accepted | Dependency failures should not trigger unnecessary restarts. |
| Increase resource allocation | Accepted provisionally | OOM events justify an increase, but final sizing requires workload testing. |
| Add startup probe | Accepted | Protects application initialization. |
| Update rolling deployment strategy | Accepted | Protects available replicas during deployment. |
| Use Kubernetes Secrets | Accepted | Removes plaintext credentials from the manifest. |
| Immediate deployment rollback | Conditional | Previous configuration and database compatibility must be verified first. |

## 4. Verification Approach

- Cross-reference AI-generated conclusions against the supplied incident evidence.
- Review generated Kubernetes configuration against the documented application contract.
- Distinguish confirmed failures from suspected issues, such as CPU throttling.
- Review production commands for namespace accuracy and operational safety.
- Use automated offline validation to check the corrected manifests.

## 5. Safety and Limitations

- No production cluster was accessed.
- No real credentials were shared or embedded in the solution.
- AI-generated recommendations were treated as proposals requiring human review.
- Live deployment, schema validation and workload testing remain necessary before production execution.

The production engineer retains responsibility for approving and executing all changes.
## 6. Local Verification Results

The automated validator was executed locally using Python and PyYAML in an isolated virtual environment.

| Test | Actual result |
|---|---|
| Corrected manifest | Passed |
| Incorrect Service target port | Correctly rejected |
| Incorrect readiness probe | Correctly rejected |
| Unsafe rolling update strategy | Correctly rejected |

The original corrected manifest was restored following negative testing.

These checks demonstrate application-specific configuration validation, not live Kubernetes behaviour or complete schema compliance.
