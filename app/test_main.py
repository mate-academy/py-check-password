import pytest

from app.main import check_password


@pytest.mark.parametrize(
    "password, expected",
    [
        # Valid passwords
        ("Pass@word1", True),
        ("Pass@123", True),
        ("Pass@word1234567", True),
        ("PASSWORD@1", True),

        # Password length
        ("", False),
        ("Pass@12", False),
        ("Pass@word12345678", False),

        # Missing required characters
        ("Password@", False),
        ("Password1", False),
        ("password@1", False),

        # Invalid characters
        ("Pass@word1 ", False),
        (" Pass@word1", False),
        ("Pass@word1\n", False),
        ("Pass@word1%", False),
        ("Pass@word1.", False),
        ("Pass@word1Ж", False),
        ("Pass@word1é", False),

        # Allowed special characters
        ("Password1$", True),
        ("Password1@", True),
        ("Password1#", True),
        ("Password1&", True),
        ("Password1!", True),
        ("Password1-", True),
        ("Password1_", True),
    ],
)
def test_check_password(
    password: str,
    expected: bool,
) -> None:
    assert check_password(password) is expected
