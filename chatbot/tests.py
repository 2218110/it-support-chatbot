from rest_framework.test import APITestCase
from rest_framework import status

class TestIntentDetectionAPI(APITestCase):

    def test_post_message_returns_expected_intents(self):
        test_cases = [

            ("I am unable to send an email since morning.", ["outlook_issue"]),
            ("My VPN keeps disconnecting.", ["vpn_issue"]),
            ("I cannot hear anyone during my Teams meeting.", ["teams_issue"]),
            ("I forgot my Windows login password.", ["password_reset"]),
            ("My account has been locked.", ["account_locked"]),
            ("The office wifi is extremely slow today.", ["network_issue"]),
            ("I am unable to print anything from my printer.", ["printer_issue"]),
            ("Could you help me install Microsoft Office?", ["software_installation"]),
            ("I need permission to open a shared folder.", ["application_access"]),
            ("Is there an ongoing Outlook outage?", ["outlook_issue", "report_outage"]),
            ("Could you check the status of my ticket?", ["incident_tracking"]),
            ("My VPN and internet are not working.", ["network_issue", "vpn_issue"]),
            ("My Outlook password has expired.", ["outlook_issue", "password_reset"]),
            ("My account is locked and I forgot my password.", ["account_locked", "password_reset"]),
            ("Outlook, Teams and VPN stopped working suddenly.", ["outlook_issue", "teams_issue", "vpn_issue"]),
            ("I need access to install an application.", ["application_access", "software_installation"]),
            ("There is a network outage affecting everyone.", ["network_issue", "report_outage"]),
            ("OUTLOOK IS NOT WORKING!!!", ["outlook_issue"]),
            ("My email, mail and mailbox are not working.", ["outlook_issue"]),
            ("Good morning, can you help me?", []),
            ("My laptop keeps restarting.", []),
            ("I cannot send emails.", []),
            ("Outlok is not responding.", []),
            ("My VPN is working fine, but Outlook isn't.", ["outlook_issue", "vpn_issue"]),
            ("I need to reset my PIN.", []),
            ("I cannot sign into my mailbox.", ["outlook_issue"]),
            ("The connection keeps dropping.", []),
            ("I cannot connect to Wi-Fi.", []),
            ("My password has expired and my account is locked.", ["account_locked", "password_reset"]),
            ("Could you provide an update on my incident?", ["incident_tracking"]),
            ]
        for message,expected_intents in test_cases:
            with self.subTest(message= message):
                
                response =  self.client.post("/api/intents/",data = {
                                    'message':message,
                                },format = 'json')        
                self.assertEqual(response.status_code,status.HTTP_200_OK)
                self.assertEqual(response.data, {"intents": expected_intents})

    def test_invalid_message_returns_400(self):
        test_cases = [
            {},
            {"message": ""},
            {"message": "   "},
            {"message": None},
            {"message": []},
            {"message": {}},
            {"message": "a" * 1001},
            ]

        for message in test_cases:
            with self.subTest(message= message):                
                response =  self.client.post("/api/intents/",data = message,format = 'json')        
                self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)
                self.assertIn("message", response.data)
                