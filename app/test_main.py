import pytest

from app.main import check_password


@pytest.mark.parametrize(
    "password",
    [
        "Pass@word1",
        "Abcdef1!",
        "Strong#123",
        "Python_2025",
        "A1@bcdef",
        "Abcdefgh1$",
        "Abcdefgh123456@",
        "A1234567@bcdefgh",
    ],
)
def test_check_password_valid(password: str) -> None:
    assert check_password(password) is True


@pytest.mark.parametrize(
    "password",
    [
        "",
        "Pass@1",
        "Abc1@de",
        "Abcdef1",
        "Abcdefgh1234567@",
        "Abcdefgh12345678@",
    ],
)
def test_check_password_invalid_length(password: str) -> None:
    assert check_password(password) is False


@pytest.mark.parametrize(
    "password",
    [
        "password@1",
        "PASSWORD@1",
        "Password@",
        "Password1",
        "Password@a",
        "12345678",
    ],
)
def test_check_password_missing_required_character(
    password: str,
) -> None:
    assert check_password(password) is False


@pytest.mark.parametrize(
    "special_character",
    ["$", "@", "#", "&", "!", "-", "_"],
)
def test_check_password_accepts_allowed_special_characters(
    special_character: str,
) -> None:
    password = f"Abcdef1{special_character}"

    assert check_password(password) is True


@pytest.mark.parametrize(
    "password",
    [
        "Abcdef1%",
        "Abcdef1*",
        "Abcdef1.",
        "Abcdef1 ",
        "Abcdef1!",
    ],
)
def test_check_password_rejects_disallowed_characters(
    password: str,
) -> None:
    expected = password == "Abcdef1!"

    assert check_password(password) is expected


@pytest.mark.parametrize(
    "password",
    [
        "Àbcdef1@",
        "Äbcdef1@",
        "Abçdef1@",
        "Abcdef١@",
    ],
)
def test_check_password_rejects_non_latin_letters_and_digits(
    password: str,
) -> None:
    assert check_password(password) is False


def test_check_password_accepts_minimum_length() -> None:
    assert check_password("Abcdef1@") is True


def test_check_password_accepts_maximum_length() -> None:
    assert check_password("Abcdefgh123456@") is True
