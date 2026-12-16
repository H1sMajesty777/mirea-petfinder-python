def find(rows: list[dict], item_id: int) -> dict:
    for row in rows:
        if row["id"] == item_id:
            return row
    raise ValueError(f"Запись №{item_id} не найдена.")


def add(rows: list[dict], **fields: str | int) -> dict:
    item_id = max((row["id"] for row in rows), default=0) + 1
    row = {"id": item_id, **fields}
    rows.append(row)
    return row


def required(value: str) -> str:
    value = value.strip()
    if not value:
        raise ValueError("Обязательное поле оставлено пустым.")
    return value


def publish(data: dict, author_id: int, kind: str, name: str,
            species: str, description: str, location: str) -> dict:
    find(data["users"], author_id)
    if kind not in ("lost", "found"):
        raise ValueError("Допустимые типы: lost, found.")
    species, location = required(species), required(location)
    animal = add(data["animals"], name=name, species=species,
                 description=description)
    return add(data["listings"], animal_id=animal["id"],
               author_id=author_id, kind=kind, location=location,
               status="open")


def search(data: dict, species: str = "", location: str = "") -> list[dict]:
    by_id = {animal["id"]: animal for animal in data["animals"]}
    return sorted(
        (row for row in data["listings"] if row["status"] == "open"
         and species.casefold()
         in by_id[row["animal_id"]]["species"].casefold()
         and location.casefold() in row["location"].casefold()),
        key=lambda row: row["id"], reverse=True,
    )


def respond(data: dict, listing_id: int, author_id: int,
            message: str) -> dict:
    listing = find(data["listings"], listing_id)
    find(data["users"], author_id)
    if listing["status"] != "open":
        raise ValueError("Объявление закрыто.")
    return add(data["responses"], listing_id=listing_id,
               author_id=author_id, message=required(message))


def close(data: dict, listing_id: int, author_id: int) -> None:
    listing = find(data["listings"], listing_id)
    if listing["author_id"] != author_id:
        raise ValueError("Закрыть объявление может только автор.")
    listing["status"] = "closed"
