def calculate_priority(incident):
    metrics = incident.get("metrics", {})
    score = 0

    if incident.get("severity") == "CRITICAL":
        score += 40
    elif incident.get("severity") == "WARNING":
        score += 20

    if metrics.get("cpu_percent", 0) >= 85:
        score += 15

    if metrics.get("memory_percent", 0) >= 90:
        score += 15

    if metrics.get("latency_ms", 0) >= 1000:
        score += 15

    if metrics.get("error_rate_percent", 0) >= 5:
        score += 15

    if incident.get("severity") == "CRITICAL":
        score = max(score, 50)

    if metrics.get("error_rate_percent", 0) >= 95:
        score = max(score, 75)

    score = min(score, 100)

    if score >= 75:
        priority = "P1"
    elif score >= 50:
        priority = "P2"
    elif score >= 25:
        priority = "P3"
    else:
        priority = "P4"

    return {
        "priority_score": score,
        "priority": priority
    }
