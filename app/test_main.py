import pytest
import app.main


@pytest.mark.parametrize(
    "password, expected",
    [
        ("", False),
        ("Pass@word1", True),
        ("Pass@wo1", True),
        ("Pass@worPass@wo1", True),
        ("Pass@1o", False),
        ("Pass@worPass@wor1", False),
        ("пароль", False),
        ("qwerty", False),
        ("Str@ng", False),
        ("qwerty@#", False),
        ("pass@wo1", False),
        ("Pass@wor", False),
        ("Pass1wor", False),
        ("Pass1wor%", False),
        ("Pass wor$", False),
    ]
)
def test_check_password(password: str, expected: bool) -> None:
    assert app.main.check_password(password) == expected
