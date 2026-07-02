import time
from my_agent.monitoring import check_pod_health
from my_agent.alerts import send_alert_email

CHECK_INTERVAL_SECONDS = 30
NAMESPACE = "poc"
ALERT_RECIPIENT = "operator@example.com"

def run_monitor_loop():
    print(f"Starting monitor loop, checking every {CHECK_INTERVAL_SECONDS}s...")
    while True:
        result = check_pod_health(NAMESPACE)

        if "error" in result:
            print(f"Monitoring error: {result['error']}")
        elif not result["healthy"]:
            issues_text = "\n".join(result["issues"])
            send_alert_email(
                to=ALERT_RECIPIENT,
                subject=f"Kubernetes alert: issues in namespace {NAMESPACE}",
                body=f"The following issues were detected:\n{issues_text}"
            )
        else:
            print(f"[{NAMESPACE}] All pods healthy.")

        time.sleep(CHECK_INTERVAL_SECONDS)

if __name__ == "__main__":
    run_monitor_loop()