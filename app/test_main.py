import pytest
from app.main import check_password


@pytest.mark.parametrize(
    "password, expected",
    [
        ("Pass@word1", True),
        ("paS$w0rd", True),
        ("&passworD1234-_@", True),
        ("&passworD1234-_@5", False),
        ("paS$w0r", False),
        ("1234$67_&", False),
        ("password1@", False),
        ("1PASSWORD@", True),
        ("pa$$word&", False),
        ("pAssword1", False),
        ("qwerty", False),
        ("Str@ng", False),
        ("paS%w0rd", False),
        ("paS$w0rd%", False),
        ("pa$$Word", False)
    ]
)
def test_if_the_function_works_correctly(
        password: str, expected: bool) -> None:
    assert check_password(password) == expected
