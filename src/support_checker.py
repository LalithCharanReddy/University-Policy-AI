
import re

STOPWORDS = {
    "what", "is", "are", "the", "a", "an", "of", "to",
    "for", "in", "on", "how", "do", "does", "can",
    "students", "student", "must", "should", "will",
    "each", "their", "they", "be", "by", "with",
    "minimum", "required"
}


def normalize_words(text):
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())

    normalized = []

    for word in words:
        if word.endswith("s") and len(word) > 3:
            word = word[:-1]

        normalized.append(word)

    return normalized


def check_support(question, policy_content):
    question_words = set(normalize_words(question))
    policy_words = set(normalize_words(policy_content))

    important_words = question_words - STOPWORDS

    if not important_words:
        return False, 0.0

    matched_words = important_words.intersection(policy_words)

    coverage = len(matched_words) / len(important_words)

    # Additional check for percentage-related questions
    percentage_requested = any(
        word in question_words
        for word in ["percentage", "percent"]
    )

    percentage_present = (
        "percent" in policy_words
        or "%" in policy_content
    )

    if percentage_requested and not percentage_present:
        return False, coverage

    # Require at least half of important question terms
    supported = coverage >= 0.5

    return supported, coverage
