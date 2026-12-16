import json

import pytest

from models import Listing
from registry import Registry
from storage import load, save


@pytest.fixture
def data() -> Registry:
    result = Registry()
    result.add_user("Alex")
    result.add_user("Ira")
    return result


def listing(data: Registry) -> Listing:
    return data.publish(1, "lost", "Max", "Cat", "Grey", "Moscow")


def test_search(data):
    expected = listing(data)
    assert data.search("CAT", "mos") == [expected]
    assert data.search("dog") == []


def test_reject_invalid_publication(data):
    with pytest.raises(ValueError):
        data.publish(1, "sale", "", "Cat", "", "Moscow")
    assert data.animals == []


def test_response(data):
    expected = listing(data)
    response = data.respond(1, 2, "I saw Max")
    assert response.listing is expected
    assert response.message == "I saw Max"


def test_restrict_closure(data):
    listing(data)
    with pytest.raises(ValueError):
        data.close(1, 2)
    data.close(1, 1)
    assert not data.search()
    with pytest.raises(ValueError):
        data.respond(1, 2, "I saw Max")


def test_json_round_trip(data, tmp_path):
    path = tmp_path / "registry.json"
    listing(data)
    data.respond(1, 2, "Видел Макса")
    save(path, data)
    restored = load(path)
    assert restored.responses == data.responses
    assert restored.responses[0].listing is restored.listings[0]


def test_load_pr2_format(tmp_path):
    path = tmp_path / "registry.json"
    old_data = {
        "users": [{"id": 1, "name": "Alex"}],
        "animals": [{"id": 1, "name": "Max", "species": "Cat",
                     "description": "Grey"}],
        "listings": [{"id": 1, "animal_id": 1, "author_id": 1,
                      "kind": "lost", "location": "Moscow", "status": "open"}],
        "responses": [],
    }
    path.write_text(json.dumps(old_data), encoding="utf-8")
    restored = load(path)
    assert str(restored.listings[0]) == "№1 | Пропало | Cat: Max | Moscow"
    save(path, restored)
    assert json.loads(path.read_text(encoding="utf-8")) == old_data
