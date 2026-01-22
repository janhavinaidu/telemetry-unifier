import json
from main import unify_message


def load_json(filename: str):
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)


def test_format_1():
    msg = load_json("data-1.json")
    result = unify_message(msg)
    expected = load_json("data-result.json")
    assert result == expected


def test_format_2():
    msg = load_json("data-2.json")
    result = unify_message(msg)
    expected = load_json("data-result.json")
    assert result == expected
