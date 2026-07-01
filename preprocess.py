import re

# Common English contractions
CONTRACTIONS = {
    "can't": "cannot",
    "won't": "will not",
    "i'm": "i am",
    "it's": "it is",
    "don't": "do not",
    "didn't": "did not",
    "doesn't": "does not",
    "isn't": "is not",
    "aren't": "are not",
    "wasn't": "was not",
    "weren't": "were not",
    "you're": "you are",
    "we're": "we are",
    "they're": "they are",
    "i've": "i have",
    "you've": "you have",
    "that's": "that is",
    "there's": "there is",
    "what's": "what is",
    "let's": "let us",
    "couldn't": "could not",
    "shouldn't": "should not",
    "wouldn't": "would not"
}


def expand_contractions(text):
    """Replace contractions with full forms."""
    for contraction, expanded in CONTRACTIONS.items():
        text = re.sub(
            r"\b" + re.escape(contraction) + r"\b",
            expanded,
            text,
            flags=re.IGNORECASE
        )
    return text


def preprocess_text(text):
    """
    Perform text preprocessing:
    1. Lowercase
    2. Expand contractions
    3. Remove punctuation
    4. Normalize whitespace
    """

    # Convert to lowercase
    text = text.lower()

    # Expand contractions
    text = expand_contractions(text)

    # Remove punctuation
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text


if __name__ == "__main__":
    while True:
        sentence = input("Enter text: ")

        if sentence.lower() == "exit":
            break

        print("Processed Text:")
        print(preprocess_text(sentence))
        print()