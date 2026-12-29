import json
import random

with open("data/incidents.json") as file:
    incidents = json.load(file)

for incident in incidents:
    incident_type = incident["incident"]

    metrics = {
        "cpu_percent": random.randint(20, 60),
        "memory_percent": random.randint(30, 65),
        "latency_ms": random.randint(50, 250),
        "error_rate_percent": round(random.uniform(0, 1), 2)
    }

    log = "Application operating normally"

    if incident_type == "High CPU Usage":
        metrics["cpu_percent"] = random.randint(90, 99)
        log = "CPU utilization exceeded threshold"

    elif incident_type == "Memory Exhaustion":
        metrics["memory_percent"] = random.randint(95, 99)
        log = "OutOfMemoryError detected"

    elif incident_type == "Database Connection Failure":
        metrics["latency_ms"] = random.randint(2000, 5000)
        log = "Database connection pool exhausted"

    elif incident_type == "High API Latency":
        metrics["latency_ms"] = random.randint(1000, 3000)
        log = "Downstream request timeout"

    elif incident_type == "HTTP 500 Error":
        metrics["error_rate_percent"] = random.randint(10, 30)
        log = "Unhandled application exception"

    elif incident_type == "Service Unavailable":
        metrics["error_rate_percent"] = 100
        log = "No healthy upstream endpoints"

    incident["metrics"] = metrics
    incident["log"] = log

with open("data/telemetry.json", "w") as file:
    json.dump(incidents, file, indent=4)

print("Telemetry generated successfully.")
