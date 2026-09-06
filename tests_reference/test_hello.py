from tests_reference.conftest import import_solution

hello_world = import_solution("hello", "hello_world")


def test_returns_exact_string() -> None:
    assert hello_world() == "Hello, world"


def test_returns_str_type() -> None:
    assert isinstance(hello_world(), str)


def test_result_is_stable_across_calls() -> None:
    assert hello_world() == hello_world()
