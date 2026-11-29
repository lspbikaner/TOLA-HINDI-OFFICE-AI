def count_lines(text: str) -> int:
    """Return the number of lines in the given text."""
    if not text:
        return 0
    return len(text.splitlines())


def count_words(text: str) -> int:
    """Return the number of whitespace-separated words in the given text."""
    if not text:
        return 0
    return len(text.split())


def analyze_text(text: str) -> dict:
    """Return a dictionary containing both line count and word count."""
    return {
        "lines": count_lines(text),
        "words": count_words(text)
    }
