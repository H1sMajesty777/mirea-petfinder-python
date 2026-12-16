from sys import exit


def main():
    kind = input("Тип объявления (lost/found): ").strip().lower()
    species = input("Вид животного: ").strip()
    location = input("Место пропажи или находки: ").strip()
    if kind not in ("lost", "found") or not species or not location:
        print("Укажите тип объявления, вид животного и место.")
        exit(1)

    if kind == "lost":
        title = "Пропало животное"
    else:
        title = "Найдено животное"
    print(f"{title} | {species} | {location}")


if __name__ == "__main__":
    main()
