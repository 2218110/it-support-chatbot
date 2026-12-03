from src.text_processor import normalize_text

test_cases = [
    "OUTLOOK NOT WORKING",
    "  VPN not working  ",
    "My   Outlook    crashes",
    "Outlook!!! Not working??",
    "ERROR 404",
    "VPN\tconnection\nfailed",
    "Outlook/Teams",
    "INC0012345",
    "",
    "!!!",
]

for text in test_cases:
    print(f"{text!r} -> {normalize_text(text)!r}")