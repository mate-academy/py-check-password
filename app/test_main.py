from typing import Any

import pytest

from app import main


@pytest.mark.parametrize(
    "password",
    [
        "Pass@word1",
        "Aa1$aaaa",
        "Aa1$aaaaaaaaaaaa",
        "A1$bcdefg",
        "ABCDEFG1$",
        "1234567A$",
        "Pass$word1",
        "Pass#word1",
        "Pass&word1",
        "Pass!word1",
        "Pass-word1",
        "Pass_word1",
        "Pass@@@@1",
        "Zz9_zzzz",
        "aAbBcCdD1!",
        "PASSWORD1!",
    ],
)
def test_should_return_true_for_valid_password(password: str) -> None:
    assert main.check_password(password) is True


@pytest.mark.parametrize(
    "password",
    [
        "",
        "A",
        "Aa1$",
        "Aa1$aaa",
        "Aa1$aaaaaaaaaaaaa",
        "Aa1$aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        "Aa1$" + "a" * 10000,
        "a" * 8,
        "A" * 16,
    ],
)
def test_should_return_false_for_wrong_length(password: str) -> None:
    assert main.check_password(password) is False


@pytest.mark.parametrize(
    "password",
    [
        "qwerty",
        "Str@ng",
        "password1!",
        "Password!!",
        "Password11",
        "password",
        "PASSWORD",
        "12345678",
        "$$$$$$$$",
        "--------",
        "Password",
        "password1",
        "password!",
        "PASSWORD1",
        "PASSWORD!",
        "12345678!",
        "!@#$&-_!",
        "1234567!",
        "Abcdefgh",
        "abcdefg1",
    ],
)
def test_should_return_false_when_required_character_is_missing(
    password: str,
) -> None:
    assert main.check_password(password) is False


@pytest.mark.parametrize(
    "password",
    [
        "Pass word1!",
        "Pass%word1",
        "Pass*word1",
        "Pass+word1",
        "Pass=word1",
        "Pass.word1",
        "Pass,word1",
        "Pass?word1",
        "Pass/word1",
        "Pass(word1",
        "Pass~word1",
        "Pass^word1",
        "Pass:word1",
        "Pass;word1",
        "Pass\tword1!",
        "Pass\nword1!",
        "Пароль1$ааа",
        "Passwörd1$",
        "Pässword1$",
        "Pass@word1é",
        "Pass@word1中",
        "Pass@word1😀",
        "Pass@word1 ",
        " Pass@word1",
    ],
)
def test_should_return_false_for_forbidden_characters(
    password: str,
) -> None:
    assert main.check_password(password) is False


@pytest.mark.parametrize(
    "password",
    [
        None,
        12345678,
        3.14,
        True,
        object(),
    ],
)
def test_should_raise_type_error_for_incorrect_type(
    password: Any,
) -> None:
    with pytest.raises(TypeError):
        main.check_password(password)


def test_should_return_bool_type() -> None:
    assert isinstance(main.check_password("Pass@word1"), bool)
    assert isinstance(main.check_password("qwerty"), bool)
