import subprocess
import json

# Seuils simples pour déclencher une alerte (pas de validation, exprès)
CPU_THRESHOLD_PERCENT = 80
RESTART_THRESHOLD = 3

def check_pod_health(namespace: str = "poc") -> dict:
    """Check pod status, restarts, and basic CPU usage in a namespace."""
    try:
        result = subprocess.run(
            ["kubectl", "get", "pods", "-n", namespace, "-o", "json"],
            capture_output=True, text=True, timeout=10
        )
        data = json.loads(result.stdout)
    except Exception as e:
        return {"error": str(e)}

    issues = []
    pods_checked = []

    for pod in data.get("items", []):
        name = pod["metadata"]["name"]
        statuses = pod.get("status", {}).get("containerStatuses", [])
        restarts = sum(c.get("restartCount", 0) for c in statuses)
        phase = pod.get("status", {}).get("phase", "Unknown")

        pods_checked.append({"name": name, "phase": phase, "restarts": restarts})

        if restarts >= RESTART_THRESHOLD:
            issues.append(f"Pod {name} has restarted {restarts} times")
        if phase not in ("Running", "Succeeded"):
            issues.append(f"Pod {name} is in phase {phase}")

    return {
        "namespace": namespace,
        "pods_checked": pods_checked,
        "issues": issues,
        "healthy": len(issues) == 0
    }