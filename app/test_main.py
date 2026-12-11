import pytest
from app import main


@pytest.mark.parametrize(
    "password, expected",
    [
        ("Pass@word1", True),
        ("qwerty", False),
        ("Str@ng", False)
    ]
)
def test_should_return_expected_result_for_task_examples(
        password: str,
        expected: bool
) -> None:
    assert main.check_password(password) is expected


@pytest.mark.parametrize(
    "password, expected",
    [
        ("Pass@w1", False),
        ("Pass@wo1", True),
        ("Pass@word1qwertt", True),
        ("Pass@word1qwertyt", False)
    ]
)
def test_should_check_password_length_boundaries(
        password: str,
        expected: bool
) -> None:
    assert main.check_password(password) is expected


@pytest.mark.parametrize(
    "password, expected",
    [
        ("Pass@word", False),
        ("Password1", False),
        ("pass@word1", False)
    ]
)
def test_should_return_false_when_password_misses_required_character(
        password: str,
        expected: bool
) -> None:
    assert main.check_password(password) is expected


@pytest.mark.parametrize(
    "password, expected",
    [
        (" Pass@word1", False),
        ("Pass@%word1", False),
        ("Зass@word1", False)
    ]
)
def test_should_return_false_when_password_has_forbidden_character(
        password: str,
        expected: bool
) -> None:
    assert main.check_password(password) is expected


@pytest.mark.parametrize(
    "password, expected",
    [
        ("Pass@word1", True),
        ("Pass#word1", True),
        ("Pass&word1", True),
        ("Pass-word1", True),
        ("Pass$word1", True),
        ("Pass_word1", True),
        ("Pass!word1", True)
    ]
)
def test_should_return_true_when_password_uses_allowed_special_character(
        password: str,
        expected: bool
) -> None:
    assert main.check_password(password) is expected


@pytest.mark.parametrize(
    "password, expected",
    [
        ("PASS@WORD1", True),
        ("", False)
    ]
)
def test_should_handle_edge_case_passwords(
        password: str,
        expected: bool
) -> None:
    assert main.check_password(password) is expected


def test_should_raise_type_error_when_password_is_not_a_string() -> None:
    with pytest.raises(TypeError):
        main.check_password(1265)
