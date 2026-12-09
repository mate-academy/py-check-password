import pytest

from app.main import check_password


@pytest.mark.parametrize(
    "password, expected",
    [
        ("Pass@word1", True),
        ("qwerty", False),
        ("Str@ng", False),
        ("pass@word1", False),
        ("Pass@word", False),
        ("Password1", False),
        ("Pass@word12345678", False),
        ("Pass@12", False),
        ("Str@ng", False),
    ]
)
def test_check_password(password: str, expected: bool) -> None:
    assert check_password(password) == expected
