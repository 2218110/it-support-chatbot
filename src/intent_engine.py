from src.text_processor import normalize_text


def detect_intent(
    text: str,
    default_keywords: dict[str, set[str]]
) -> set[str]:
    """Engine V2 - Identify candidate intents using set-based keyword matching."""

    tokenized_set = set(normalize_text(text).split())
    intents = set()

    for intent, keywords in default_keywords.items():
        if not tokenized_set.isdisjoint(keywords):
            intents.add(intent)

    return intents