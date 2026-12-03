def normalize_text(text:str)->str:
    text = text.lower()
    cleaned = []

    text = "".join(char if char.isalnum() or char.isspace() else " "  for char in text)

    return " ".join(text.split())

