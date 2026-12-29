# AIOps Incident Investigator

An SRE incident investigation toolkit for analyzing
simulated production incidents using telemetry,
rule-based prioritization and AI agent instructions.

## Features

- Automated incident simulation
- Synthetic metrics and application logs
- Evidence-based incident analysis
- Suspected root cause identification
- P1-P4 incident prioritization
- Automated Markdown reports
- Reusable AI agent skill
- Automated unit testing

## Technology Stack

- Python
- JSON
- Markdown
- Git
- AI Agent Skills

## Getting Started

Run the investigation pipeline:

    python src/incident_simulator.py
    python src/telemetry_generator.py
    python src/incident_analyzer.py
    python src/report_generator.py

## Testing

    python -m unittest discover -s tests -v

## AI Agent Integration

SKILL.md provides instructions for AI agents to
investigate incidents and recommend remediation.

## Limitations

Uses simulated telemetry and rule-based analysis.
Requires validation before production use.

## Author

Sujan Bhattarai
Site Reliability Engineer
