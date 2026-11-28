import pytest
from app.main import check_password


def test_password_wrong_characters() -> None:
    password = "Password12**"
    result = check_password(password)
    assert result == False


def test_password_no_uppercase() -> None:
    password = "password12$$"
    result = check_password(password)
    assert result == False


def test_password_no_digits() -> None:
    password = "Password$$"
    result = check_password(password)
    assert result == False


def test_password_no_special_symbol() -> None:
    password = "Password12"
    result = check_password(password)
    assert result == False


def test_min_password_length() -> None:
    password = "Pas2$"
    result = check_password(password)
    assert result == False


def test_max_password_length() -> None:
    password = "Password2026$$$ToooLong"
    result = check_password(password)
    assert result == False


def test_character_requirements() -> None:
    password = "notpassword"
    result = check_password(password)
    assert result == False


def test_correct_password() -> None:
    password = "Password26$"
    result = check_password(password)
    assert result == True
