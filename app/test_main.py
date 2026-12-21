import pytest

from app.main import check_password


@pytest.mark.parametrize(
    "password, expected",
    [
        ("Pass@word1", True),
        ("qwerty", False),
        ("Str@ng", False),

        ("P@ss123", False),
        ("P@ss1234", True),
        ("P@ssword12345678", True),
        ("P@ssword123456789", False),
        ("", False),

        ("Pass@word", False),
        ("Password1", False),
        ("pass@word1", False),

        ("Pass%word1", False),
        ("Pass word1", False),
        ("Пароль@123", False),

        ("Pass$word1", True),
        ("Pass#word1", True),
        ("Pass&word1", True),
        ("Pass!word1", True),
        ("Pass-word1", True),
        ("Pass_word1", True),
    ]
)
def test_check_password(password: str, expected: bool) -> None:
    assert check_password(password) == expected
