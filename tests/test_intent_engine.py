import unittest

from src.intent_engine import detect_intent
from src.config import DEFAULT_INTENT_KEYWORDS


class TestIntentEngine(unittest.TestCase):

    def test_intent_detection(self):
        test_cases = [
            ("Outlook not working", {"outlook_issue"}),
            ("VPN not connecting", {"vpn_issue"}),
            (
                "Outlook password not working",
                {"outlook_issue", "password_reset"},
            ),
            ("Outlook email mailbox", {"outlook_issue"}),
            ("VPN and Teams", {"vpn_issue", "teams_issue"}),
            ("OUTLOOK!!!", {"outlook_issue"}),
            ("Hello", set()),
            ("", set()),
            ("!!!", set()),
            ("outlooks", set()),
            (
                "Report Outlook outage",
                {"outlook_issue", "report_outage"},
            ),
        ]

        for text, expected in test_cases:
            with self.subTest(text=text):
                result = detect_intent(text, DEFAULT_INTENT_KEYWORDS)
                self.assertEqual(result, expected)

    def test_empty_configuration(self):
        result = detect_intent("Outlook not working", {})
        self.assertEqual(result, set())

    def test_custom_configuration(self):
        custom_keywords = {
            "hardware_issue": {"keyboard", "mouse", "monitor"}
        }

        result = detect_intent(
            "My keyboard is not working",
            custom_keywords
        )

        self.assertEqual(result, {"hardware_issue"})

    def test_return_type(self):
        result = detect_intent("Hello", DEFAULT_INTENT_KEYWORDS)
        self.assertIsInstance(result, set)


if __name__ == "__main__":
    unittest.main()