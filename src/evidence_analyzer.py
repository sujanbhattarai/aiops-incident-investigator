def analyze_evidence(incident):
    metrics = incident.get("metrics", {})
    log = incident.get("log", "").lower()
    evidence = []

    if metrics.get("cpu_percent", 0) >= 85:
        evidence.append("High CPU utilization")

    if metrics.get("memory_percent", 0) >= 90:
        evidence.append("High memory utilization")

    if metrics.get("latency_ms", 0) >= 1000:
        evidence.append("Elevated response latency")

    if metrics.get("error_rate_percent", 0) >= 5:
        evidence.append("Elevated application error rate")

    if log and log != "normal":
        evidence.append(f"Application log: {log}")

    return {
        "evidence": evidence,
        "evidence_count": len(evidence),
        "requires_investigation": bool(evidence)
    }
