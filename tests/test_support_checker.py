from src.support_checker import normalize_words, check_support


def test_normalize_words():
    result = normalize_words("students policies")
    assert result == ["student", "policie"]


def test_check_support():
    supported, coverage = check_support(
        "attendance policy",
        "attendance policy is mandatory"
    )
    assert supported is True
    assert coverage >= 0.5
