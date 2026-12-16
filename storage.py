import json
from pathlib import Path


TABLES = ("users", "animals", "listings", "responses")


def load(path: Path) -> dict:
    try:
        with path.open(encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return {key: [] for key in TABLES}
    if not isinstance(data, dict):
        raise ValueError("Ожидается JSON-объект.")
    for key in TABLES:
        if not isinstance(data.get(key), list):
            raise ValueError(f"Поле {key} должно быть списком.")
    return data


def save(path: Path, data: dict) -> None:
    temporary = path.with_suffix(".tmp")
    with temporary.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    temporary.replace(path)
