import unittest

from src.text_processor import normalize_text


class TestTextProcessor(unittest.TestCase):

    def test_normalization(self):
        test_cases = [
            ("OUTLOOK NOT WORKING", "outlook not working"),
            ("  VPN not working  ", "vpn not working"),
            ("My   Outlook    crashes", "my outlook crashes"),
            ("Outlook!!! Not working??", "outlook not working"),
            ("ERROR 404", "error 404"),
            ("VPN\tconnection\nfailed", "vpn connection failed"),
            ("Outlook/Teams", "outlook teams"),
            ("INC0012345", "inc0012345"),
            ("", ""),
            ("!!!", ""),
            ("outlook not working", "outlook not working"),
            (
                "  OUTLOOK!!! \tNot  Working?? ERROR/404\n",
                "outlook not working error 404"
            ),
        ]

        for text, expected in test_cases:
            with self.subTest(text=text):
                self.assertEqual(normalize_text(text), expected)

    def test_idempotency(self):
        text = "  OUTLOOK!!! Not Working?? "
        normalized = normalize_text(text)

        self.assertEqual(normalize_text(normalized), normalized)


if __name__ == "__main__":
    unittest.main()