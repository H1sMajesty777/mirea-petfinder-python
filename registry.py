from typing import TypeVar

from models import Animal, Listing, Record, Response, User


T = TypeVar("T", bound=Record)


def find(rows: list[T], item_id: int) -> T:
    for row in rows:
        if row.id == item_id:
            return row
    raise ValueError(f"Запись №{item_id} не найдена.")


def next_id(rows: list[T]) -> int:
    return max((row.id for row in rows), default=0) + 1


def required(value: str) -> str:
    value = value.strip()
    if not value:
        raise ValueError("Обязательное поле оставлено пустым.")
    return value


class Registry:
    def __init__(self) -> None:
        self.users: list[User] = []
        self.animals: list[Animal] = []
        self.listings: list[Listing] = []
        self.responses: list[Response] = []

    def add_user(self, name: str) -> User:
        user = User(next_id(self.users), required(name))
        self.users.append(user)
        return user

    def publish(self, author_id: int, kind: str, name: str,
                species: str, description: str, location: str) -> Listing:
        author = find(self.users, author_id)
        animal = Animal(next_id(self.animals), name,
                        required(species), description)
        listing = Listing(next_id(self.listings), animal, author,
                          kind, required(location))
        self.animals.append(animal)
        self.listings.append(listing)
        return listing

    def search(self, species: str = "", location: str = "") -> list[Listing]:
        return sorted(
            (row for row in self.listings if row.status == "open"
             and species.casefold() in row.animal.species.casefold()
             and location.casefold() in row.location.casefold()),
            key=lambda row: row.id, reverse=True,
        )

    def respond(self, listing_id: int, author_id: int,
                message: str) -> Response:
        listing = find(self.listings, listing_id)
        author = find(self.users, author_id)
        if listing.status != "open":
            raise ValueError("Объявление закрыто.")
        response = Response(next_id(self.responses), listing,
                            author, required(message))
        self.responses.append(response)
        return response

    def close(self, listing_id: int, author_id: int) -> None:
        find(self.listings, listing_id).close(find(self.users, author_id))
