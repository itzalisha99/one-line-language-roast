"""One-Line Language Roast entry: writes a single roast line to /output/entry.txt."""

LINE = "In Python, deleting one space collapses the whole program \u2014 the whitespace is load-bearing."


def validate(text):
    """Mirror the bounty gate: 1-160 chars, one line, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 160:
        raise ValueError("entry must be at most 160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
