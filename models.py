from dataclasses import dataclass, field


@dataclass
class Record:
    id: int

    def __str__(self) -> str:
        return f"{type(self).__name__} №{self.id}"


@dataclass
class Animal(Record):
    name: str
    species: str
    description: str

    def __str__(self) -> str:
        return f"{self.species}: {self.name or 'кличка неизвестна'}"


@dataclass
class User(Record):
    name: str

    def __str__(self) -> str:
        return f"Пользователь №{self.id}: {self.name}"


@dataclass(init=False)
class Listing(Record):
    animal: Animal
    author: User
    kind: str
    location: str
    _status: str = field(repr=False)

    def __init__(self, id: int, animal: Animal, author: User, kind: str,
                 location: str, status: str = "open") -> None:
        super().__init__(id)
        if kind not in ("lost", "found") or status not in ("open", "closed"):
            raise ValueError("Некорректный тип или статус объявления.")
        self.animal = animal
        self.author = author
        self.kind = kind
        self.location = location
        self._status = status

    @property
    def status(self) -> str:
        return self._status

    def close(self, requester: User) -> None:
        if requester.id != self.author.id:
            raise ValueError("Закрыть объявление может только автор.")
        self._status = "closed"

    def __str__(self) -> str:
        title = "Пропало" if self.kind == "lost" else "Найдено"
        return f"№{self.id} | {title} | {self.animal} | {self.location}"


@dataclass
class Response(Record):
    listing: Listing
    author: User
    message: str

    def __str__(self) -> str:
        heading = f"№{self.id} к объявлению №{self.listing.id}"
        return f"{heading} | {self.author}: {self.message}"
