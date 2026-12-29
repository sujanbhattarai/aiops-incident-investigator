import unittest
from src.priority_engine import calculate_priority
from src.evidence_analyzer import analyze_evidence


class TestIncidentInvestigator(unittest.TestCase):

    def test_service_outage(self):
        incident = {
            "severity": "WARNING",
            "metrics": {"error_rate_percent": 100}
        }
        self.assertEqual(
            calculate_priority(incident)["priority"], "P1"
        )

    def test_critical_incident(self):
        incident = {
            "severity": "CRITICAL",
            "metrics": {"cpu_percent": 97}
        }
        self.assertEqual(
            calculate_priority(incident)["priority"], "P2"
        )

    def test_healthy_service(self):
        self.assertEqual(
            calculate_priority({})["priority"], "P4"
        )

    def test_cpu_evidence(self):
        result = analyze_evidence({
            "metrics": {"cpu_percent": 95}
        })
        self.assertIn(
            "High CPU utilization", result["evidence"]
        )

    def test_missing_telemetry(self):
        result = analyze_evidence({})
        self.assertEqual(result["evidence_count"], 0)
        self.assertFalse(result["requires_investigation"])


if __name__ == "__main__":
    unittest.main()
