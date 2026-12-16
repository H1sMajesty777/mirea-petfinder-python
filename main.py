from sys import exit


def main():
    try:
        capacity = int(input("Вместимость помещения: "))
        attendees = int(input("Ожидаемое число участников: "))
        if capacity <= 0 or attendees <= 0:
            raise ValueError
    except ValueError:
        print("Введите положительные целые числа.")
        exit(1)

    required = attendees + (attendees + 9) // 10
    if capacity >= required:
        print(f"Помещение подходит. Свободных мест: {capacity - required}.")
    else:
        print(f"Помещение не подходит. Не хватает мест: {required - capacity}.")


if __name__ == "__main__":
    main()
