from math import ceil


def main():
    try:
        capacity = int(input("Вместимость помещения: "))
        attendees = int(input("Ожидаемое число участников: "))
        if capacity <= 0 or attendees <= 0:
            raise ValueError
    except ValueError:
        print("Введите положительные целые числа.")
        return

    required = ceil(attendees * 1.1)
    if capacity >= required:
        print(f"Помещение подходит. Свободных мест: {capacity - required}.")
    else:
        print(f"Помещение не подходит. Не хватает мест: {required - capacity}.")


if __name__ == "__main__":
    main()
