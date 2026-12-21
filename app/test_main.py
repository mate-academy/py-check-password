import pytest

from app.main import check_password


@pytest.mark.parametrize(
    "password,expected",
    [
        ("Pass@word1", True),
        ("Abcdef1$", True),
        ("Abcdef123456789$", True),
        ("Abcdef1@", True),
        ("Abcdef1#", True),
        ("Abcdef1&", True),
        ("Abcdef1!", True),
        ("Abcdef1-", True),
        ("Abcdef1_", True),
        ("", False),
        ("Abcd1$g", False),
        ("Abcdef1234567890$", False),
        ("abcdef1$", False),
        ("Abcdefgh$", False),
        ("Abcdefg1", False),
        ("Abcdef1%", False),
        ("Abcdef1 ", False),
        ("Пароль1$", False),
    ],
)
def test_check_password(password: str, expected: bool) -> None:
    assert check_password(password) is expected
