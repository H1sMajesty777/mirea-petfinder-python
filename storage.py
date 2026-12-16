from dataclasses import asdict
import json
from pathlib import Path

from models import Animal, Listing, Response, User
from registry import Registry, find


def load(path: Path) -> Registry:
    registry = Registry()
    try:
        with path.open(encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return registry

    registry.users = [User(**row) for row in data["users"]]
    registry.animals = [Animal(**row) for row in data["animals"]]
    for row in data["listings"]:
        registry.listings.append(Listing(
            row["id"], find(registry.animals, row["animal_id"]),
            find(registry.users, row["author_id"]), row["kind"],
            row["location"], row["status"],
        ))
    for row in data["responses"]:
        registry.responses.append(Response(
            row["id"], find(registry.listings, row["listing_id"]),
            find(registry.users, row["author_id"]), row["message"],
        ))
    return registry


def save(path: Path, registry: Registry) -> None:
    data = {
        "users": [asdict(user) for user in registry.users],
        "animals": [asdict(animal) for animal in registry.animals],
        "listings": [
            {"id": row.id, "animal_id": row.animal.id,
             "author_id": row.author.id, "kind": row.kind,
             "location": row.location, "status": row.status}
            for row in registry.listings
        ],
        "responses": [
            {"id": row.id, "listing_id": row.listing.id,
             "author_id": row.author.id, "message": row.message}
            for row in registry.responses
        ],
    }
    temporary = path.with_suffix(".tmp")
    with temporary.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    temporary.replace(path)
