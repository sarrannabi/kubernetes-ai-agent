from datetime import datetime

# Pas de vrai SMTP pour l'instant - on simule en loggant dans un fichier
ALERT_LOG_PATH = "alerts_sent.log"

def send_alert_email(to: str, subject: str, body: str) -> dict:
    """Simulate sending an alert email by logging it instead of using real SMTP."""
    timestamp = datetime.now().isoformat()
    entry = f"[{timestamp}] TO: {to} | SUBJECT: {subject} | BODY: {body}\n"

    with open(ALERT_LOG_PATH, "a") as f:
        f.write(entry)

    print(f"[SIMULATED EMAIL] {entry.strip()}")

    return {"success": True, "simulated": True, "to": to, "subject": subject}