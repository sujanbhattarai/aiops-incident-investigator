import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

with open("data/analyzed_incidents.json") as file:
    incidents = json.load(file)

priorities = Counter(i["priority"] for i in incidents)

report = [
    "# SRE Incident Investigation Report",
    "",
    f"Generated: {datetime.now(timezone.utc).isoformat()}",
    "",
    "## Executive Summary",
    "",
    f"- Total incidents: {len(incidents)}",
    f"- P1 incidents: {priorities['P1']}",
    f"- P2 incidents: {priorities['P2']}",
    f"- P3 incidents: {priorities['P3']}",
    f"- P4 incidents: {priorities['P4']}",
    "",
    "## Incident Investigations",
    ""
]

for incident in sorted(incidents, key=lambda i: i["priority"]):
    report.extend([
        f"### {incident['service']} - {incident['incident']}",
        "",
        f"- Priority: {incident['priority']}",
        f"- Severity: {incident['severity']}",
        f"- Status: {incident['status']}",
        f"- Suspected root cause: {incident.get('root_cause', 'Unknown')}",
        f"- Recommended action: {incident.get('action', 'Investigate')}",
        "",
        "**Evidence:**",
        ""
    ])

    for evidence in incident.get("evidence", []):
        report.append(f"- {evidence}")

    report.extend(["", "---", ""])

Path("docs").mkdir(exist_ok=True)

Path("docs/incident_report.md").write_text(
    "\n".join(report), encoding="utf-8"
)

print("Incident report generated successfully.")
print("Location: docs/incident_report.md")
