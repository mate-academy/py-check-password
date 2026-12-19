import pytest

from app.main import check_password


@pytest.mark.parametrize(
    "password,expected",
    [
        ("Pass@word1", True),
        ("Pass@wo", False),
        ("Pass@wo1", True),
        ("Pass@word1234567", True),
        ("Pass@word12345678", False),
        ("Pass@word", False),
        ("Password1", False),
        ("pass@word1", False),
        ("Пass@word1", False),
        ("Pass@word.?", False),
        ("", False),
    ],
    ids=[
        "valid",
        "7_characters",
        "8_characters",
        "16_characters",
        "17_characters",
        "no_digit",
        "no_special_character",
        "no_uppercase_letter",
        "not_latin_letter",
        "unacceptable_special_character",
        "empty_string",
    ]
)
def test_check_password(password: str, expected: bool) -> None:
    assert check_password(password) == expected
