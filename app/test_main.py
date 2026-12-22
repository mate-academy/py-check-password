import app.main as main


def test_no_digit_in_password() -> None:
    assert main.check_password("Pass@word") is False


def test_no_special_char_in_password() -> None:
    assert main.check_password("Password1") is False


def test_no_uppercase_in_password() -> None:
    assert main.check_password("pass@word1") is False


def test_password_is_too_short() -> None:
    assert main.check_password("Pas@wo1") is False


def test_password_is_too_long() -> None:
    assert main.check_password("Pas@wo1Pas@wo1Pas") is False


def test_is_accept_special_char() -> None:
    assert main.check_password("$@#&!-_1P") is True
