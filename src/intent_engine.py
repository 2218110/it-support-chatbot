from src.text_processor import normalize_text

def build_inverted_index(
    intent_keywords: dict[str, set[str]]
) -> dict[str, set[str]]:

    inverted_index: dict[str, set[str]] = {}

    for intent, keywords in intent_keywords.items():
        for keyword in keywords:

            if keyword not in inverted_index:
                inverted_index[keyword] = set()
            inverted_index[keyword].add(intent)
    return inverted_index

def detect_intent(
    text: str,
    inverted_index: dict[str, set[str]]
) -> set[str]:
    """Engine V3 - Identify candidate intents using an inverted index. keyword to intent matching."""
    intents = set()
    tokenized_set = set(normalize_text(text).split())
    for token in tokenized_set:
        intents.update(inverted_index.get(token,())) 
    return intents
        
    
