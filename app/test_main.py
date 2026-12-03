from app import main

import pytest


@pytest.mark.parametrize(
    "password,result",
    [
        ("Pass@word1", True),
        ("qwertyqq", False),
        ("Str@ngqqq", False),
        ("Pass@word1Pass@word1Pass@word1", False),
        ("Str@ыgq0", False),
        ("Str@ng", False),
        ("qwer@0ty", False),
    ]
)
def test_check_password(password: str, result: bool) -> None:
    assert main.check_password(password) == result
