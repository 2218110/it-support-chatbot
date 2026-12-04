#V1 of the intent engine using default keyword dict.
from src.text_processor import normalize_text


def detect_intent(text:str,
                  default_keywords : dict[str,set[str]]
                  ) -> set[str]:
    # tokenizing the input text using processor module
    tokenized_set = set(normalize_text(text).split())
    print(tokenized_set)
    intents = set()
    for token in tokenized_set:
        for intent,keywords in default_keywords.items():
            if token in keywords:
                intents.add(intent)
    return intents

if __name__ == "__main__":
    DEFAULT_INTENT_KEYWORDS: dict[str, set[str]] = {
    "outlook_issue": {"outlook", "email", "mail", "mailbox"},
    "vpn_issue": {"vpn", "anyconnect", "globalprotect"},
    "teams_issue": {"teams"},
    "password_reset": {"password", "forgot", "expired"},
    "account_locked": {"locked", "lockout"},
    "network_issue": {"network", "internet", "wifi", "ethernet"},
    "printer_issue": {"printer", "printing", "scanner"},
    "software_installation": {"install", "installation"},
    "application_access": {"permission", "access"},
    "report_outage": {"outage", "downtime"},
    "incident_tracking": {"incident", "ticket"},
}
    res = detect_intent(input("Please enter your message::"),DEFAULT_INTENT_KEYWORDS)
    print(res)
