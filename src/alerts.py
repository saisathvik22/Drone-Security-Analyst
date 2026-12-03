
def generate_alert(time, description):
    alerts = []
    text = description.lower()

    if time.startswith("00:") and "person" in text:
        alerts.append(
            "Person detected near the gate at midnight"
        )

    if "standing" in text:
        alerts.append(
            "Possible loitering activity detected"
        )

    return alerts
