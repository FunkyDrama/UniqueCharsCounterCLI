import pytest
from cli_string.main import count_chars_in_string


@pytest.mark.parametrize(
    "input_string, expected_output",
    [
        ("abracadabra", "cd"),
        ("hello world", "he wrd"),
        ("aabbcddeeffgghhii", "c"),
        ("aabbcddeeffgghhii", "c"),
        ("Тут повний рядок українською мовою", "пийядаїсьм"),
        ("Русні цейво і тойво", "руснцет"),
    ],
)
def test_success(input_string, expected_output):
    assert count_chars_in_string(input_string) == expected_output


@pytest.mark.parametrize(
    "invalid_input",
    [12345, None, "", {"key": "value"}, ["a", "b", "c"]],
    ids=["int", "None", "empty_string", "dict", "list"],
)
def test_type_error(invalid_input):
    with pytest.raises(TypeError):
        count_chars_in_string(invalid_input)


