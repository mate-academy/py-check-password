import pytest
from app.main import check_password


@pytest.mark.parametrize(
    "password, expected",
    [
        ("", False),
        ("Str@ng1", False),
        ("Pass@word1", True),
        ("pass@word1", False),
        ("Pass@word", False),
        ("Password1", False),
        ("Pass[word1", False),
        ("Ps@word1", True),
        ("Qwertyuiopas@1jkl", False),
        ("Psssssssss@word1", True),
    ],
)
def test_password(password: str, expected: bool) -> None:
    assert check_password(password) == expected
