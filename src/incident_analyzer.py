from priority_engine import calculate_priority
from evidence_analyzer import analyze_evidence
import json
from collections import Counter

KNOWLEDGE_BASE = {
    "High CPU Usage": {
        "root_cause": "Resource saturation or traffic spike",
        "action": "Check CPU metrics and evaluate scaling"
    },
    "Memory Exhaustion": {
        "root_cause": "Memory leak or insufficient memory",
        "action": "Analyze memory usage and container limits"
    },
    "Database Connection Failure": {
        "root_cause": "Database connectivity or pool exhaustion",
        "action": "Check database health and connections"
    },
    "High API Latency": {
        "root_cause": "Slow downstream dependency",
        "action": "Analyze distributed traces and response times"
    },
    "HTTP 500 Error": {
        "root_cause": "Application exception or dependency failure",
        "action": "Inspect application logs and recent deployments"
    },
    "Service Unavailable": {
        "root_cause": "Unhealthy service or infrastructure failure",
        "action": "Check service health and infrastructure"
    }
}

with open("data/telemetry.json") as file:
    incidents = json.load(file)

for incident in incidents:
    analysis = KNOWLEDGE_BASE.get(incident["incident"], {})
    incident.update(analysis)
    incident.update(analyze_evidence(incident))
    incident.update(calculate_priority(incident))

with open("data/analyzed_incidents.json", "w") as file:
    json.dump(incidents, file, indent=4)

severity = Counter(i["severity"] for i in incidents)
services = Counter(i["service"] for i in incidents)

print("\n===== INCIDENT ANALYSIS REPORT =====")
print(f"Total incidents: {len(incidents)}")
print(f"Critical incidents: {severity['CRITICAL']}")
print(f"Warning incidents: {severity['WARNING']}")

print("\nIncidents by service:")
for service, count in services.most_common():
    print(f"{service}: {count}")

print("\nAnalysis report saved successfully.")
