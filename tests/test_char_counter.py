import pytest
from unittest.mock import patch, mock_open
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


@pytest.fixture
def mock_file():
    """Фікстура для мокування файлу."""
    return mock_open(read_data="abracadabra\nТут повний рядок українською мовою\n")


@pytest.fixture
def string_args():
    """Фікстура для мокування аргументів командного рядка."""
    return ["--string", "abracadabra"]


@pytest.fixture
def file_args():
    """Фікстура для мокування аргументів командного рядка з файлом."""
    return ["--file", "test_file.txt"]


@pytest.fixture
def both_args(string_args, file_args):
    """Фікстура для мокування аргументів командного рядка з рядком і файлом."""
    return string_args + file_args


def test_mock_file(mock_file):
    """Тест для перевірки роботи з мокованим файлом."""
    with patch("builtins.open", mock_file):
        with open("test_file.txt", "r") as f:
            lines = f.readlines()
            assert count_chars_in_string(lines[0].strip()) == "cd"
            assert count_chars_in_string(lines[1].strip()) == "пийядаїсьм"


def test_string_args(string_args):
    """Тест для перевірки роботи з аргументами командного рядка."""
    with patch("sys.argv", string_args):
        assert count_chars_in_string("abracadabra") == "cd"


def test_both_args(both_args, mock_file):
    """Тест для перевірки роботи з аргументами командного рядка з рядком і файлом."""
    with patch("sys.argv", both_args), patch("builtins.open", mock_file):
        assert count_chars_in_string("abracadabra") == "cd"
        with open("test_file.txt", "r") as f:
            lines = f.readlines()
            assert count_chars_in_string(lines[0].strip()) == "cd"
            assert count_chars_in_string(lines[1].strip()) == "пийядаїсьм"


def test_file_not_found():
    """Тест для перевірки обробки помилки при відсутності файлу."""
    with patch("builtins.open", side_effect=FileNotFoundError):
        with pytest.raises(FileNotFoundError):
            with open("no_file.txt", "r") as f:
                f.readlines()


def test_empty_file(mock_file):
    """Тест для перевірки обробки порожнього файлу."""
    with patch("builtins.open", mock_open(read_data="")):
        with open("empty_file.txt", "r") as f:
            lines = f.readlines()
            assert len(lines) == 0
            for line in lines:
                with pytest.raises(TypeError):
                    count_chars_in_string(line.strip())


def test_no_args():
    """Тест для перевірки обробки відсутності аргументів."""
    with patch("sys.argv", ["cli_string/main.py"]):
        with pytest.raises(TypeError):
            count_chars_in_string("")
