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