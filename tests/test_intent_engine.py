import unittest

from src.intent_engine import detect_intent, build_inverted_index
from src.config import DEFAULT_INTENT_KEYWORDS


class TestIntentEngine(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.inverted_index = build_inverted_index(
            DEFAULT_INTENT_KEYWORDS
        )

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
                result = detect_intent(text, self.inverted_index)
                self.assertEqual(result, expected)

    def test_empty_configuration(self):
        result = detect_intent("Outlook not working", {})
        self.assertEqual(result, set())

    def test_custom_configuration(self):
        custom_keywords = {
            "hardware_issue": {"keyboard", "mouse", "monitor"}
        }

        custom_index = build_inverted_index(custom_keywords)

        result = detect_intent(
            "My keyboard is not working",
            custom_index
        )

        self.assertEqual(result, {"hardware_issue"})

    def test_return_type(self):
        result = detect_intent("Hello", self.inverted_index)
        self.assertIsInstance(result, set)

    def test_inverted_index(self):
        intent_keywords = {
            "vpn_issue": {"vpn", "connection"},
            "network_issue": {"internet", "connection"},
        }

        expected = {
            "vpn": {"vpn_issue"},
            "connection": {"vpn_issue", "network_issue"},
            "internet": {"network_issue"},
        }

        result = build_inverted_index(intent_keywords)

        self.assertEqual(result, expected)

    def test_empty_inverted_index(self):
        result = build_inverted_index({})
        self.assertEqual(result, {})

    def test_shared_keyword_detection(self):
        custom_keywords = {
            "vpn_issue": {"connection"},
            "network_issue": {"connection"},
        }

        custom_index = build_inverted_index(custom_keywords)

        result = detect_intent(
            "Connection failed",
            custom_index
        )

        self.assertEqual(
            result,
            {"vpn_issue", "network_issue"}
        )