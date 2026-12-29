import random
import json
from datetime import datetime, timezone

SERVICES = [
    "orders-api",
    "payment-api",
    "auth-service",
    "inventory-service"
]

INCIDENTS = [
    "High CPU Usage",
    "Memory Exhaustion",
    "Database Connection Failure",
    "High API Latency",
    "HTTP 500 Error",
    "Service Unavailable"
]

def generate_incident():
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "service": random.choice(SERVICES),
        "incident": random.choice(INCIDENTS),
        "severity": random.choice(["WARNING", "CRITICAL"]),
        "status": "OPEN"
    }

if __name__ == "__main__":
    incidents = [generate_incident() for _ in range(20)]

    with open("data/incidents.json", "w") as file:
        json.dump(incidents, file, indent=4)

    print("Successfully generated 20 incidents.")
