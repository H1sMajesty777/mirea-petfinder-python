import pytest

from registry import add, close, publish, respond, search
from storage import load, save


@pytest.fixture
def data(tmp_path):
    result = load(tmp_path / "registry.json")
    add(result["users"], name="Alex")
    add(result["users"], name="Ira")
    return result


def listing(data):
    return publish(data, 1, "lost", "Max", "Cat", "Grey", "Moscow")


def test_search(data):
    expected = listing(data)
    assert search(data, "CAT", "mos") == [expected]
    assert search(data, "dog") == []


def test_reject_invalid_publication(data):
    with pytest.raises(ValueError):
        publish(data, 1, "sale", "", "Cat", "", "Moscow")
    assert data["animals"] == []


def test_response(data):
    listing(data)
    assert respond(data, 1, 2, "I saw Max")["message"] == "I saw Max"


def test_restrict_closure(data):
    listing(data)
    with pytest.raises(ValueError):
        close(data, 1, 2)
    close(data, 1, 1)
    assert not search(data)
    with pytest.raises(ValueError):
        respond(data, 1, 2, "I saw Max")


def test_json_round_trip(data, tmp_path):
    path = tmp_path / "registry.json"
    listing(data)
    respond(data, 1, 2, "Видел Макса")
    save(path, data)
    assert load(path) == data
