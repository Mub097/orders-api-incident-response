
import sys
from pathlib import Path

import yaml

manifest = Path("solution/deployment-and-service.yaml")
errors = []

with manifest.open() as file:
    documents = list(yaml.safe_load_all(file))

deployment = next(
    doc for doc in documents if doc["kind"] == "Deployment"
)

service = next(
    doc for doc in documents if doc["kind"] == "Service"
)

container = deployment["spec"]["template"]["spec"]["containers"][0]

# 1. Validate Service target port
ports = container["ports"]

for port in service["spec"]["ports"]:
    target = port["targetPort"]

    if not any(
        target in (p.get("name"), p["containerPort"])
        and p["containerPort"] == 8080
        for p in ports
    ):
        errors.append("Service targetPort is incorrect.")

# 2. Validate health probes
expected_probes = {
    "readinessProbe": "/ready",
    "livenessProbe": "/live",
    "startupProbe": "/live",
}

for probe, expected_path in expected_probes.items():
    actual_path = container.get(probe, {}).get(
        "httpGet", {}
    ).get("path")

    if actual_path != expected_path:
        errors.append(f"{probe} must use {expected_path}.")

# 3. Validate database credential
database = next(
    (env for env in container.get("env", [])
     if env["name"] == "DATABASE_URL"),
    {}
)

secret = database.get("valueFrom", {}).get(
    "secretKeyRef", {}
)

if (
    "value" in database
    or secret.get("name") != "orders-api-db"
    or secret.get("key") != "DATABASE_URL"
):
    errors.append("DATABASE_URL must reference the expected Secret.")

# 4. Validate resource allocation
resources = container.get("resources", {})

for section in ["requests", "limits"]:
    for resource in ["cpu", "memory"]:
        if not resources.get(section, {}).get(resource):
            errors.append(f"Missing {section}.{resource}.")

# 5. Validate rollout strategy
strategy = deployment["spec"]["strategy"]["rollingUpdate"]

if strategy["maxUnavailable"] != 0:
    errors.append("maxUnavailable must be 0.")

if strategy["maxSurge"] != 1:
    errors.append("maxSurge must be 1.")

# Print validation results
if errors:
    print("Validation FAILED:")

    for error in errors:
        print(f" - {error}")

    sys.exit(1)

print("Validation PASSED: all manifest checks successful.")
sys.exit(0)
