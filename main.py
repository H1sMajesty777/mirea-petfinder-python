from pathlib import Path
import sys

from storage import load, save


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("registry.json")
    try:
        data = load(path)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Данные не загружены: {error}")
        return
    while True:
        try:
            print("1 Пользователь, 2 Публикация, 3 Поиск, 4 Отклик,")
            print("5 Закрыть, 6 Список откликов, 0 Выход.")
            action = input("> ").strip()
            if action == "0":
                return
            if action == "1":
                print(data.add_user(input("Имя: ")))
            elif action == "2":
                print(data.publish(
                    int(input("Автор №: ")),
                    input("Тип (lost/found): ").strip().lower(),
                    input("Кличка: ").strip(), input("Вид: "),
                    input("Описание: ").strip(), input("Место: "),
                ))
            elif action == "3":
                for listing in data.search(input("Вид: "), input("Место: ")):
                    print(listing)
            elif action == "4":
                print(data.respond(
                    int(input("Объявление №: ")),
                    int(input("Автор отклика №: ")), input("Сообщение: "),
                ))
            elif action == "5":
                data.close(int(input("Объявление №: ")),
                           int(input("Автор №: ")))
            elif action == "6":
                for response in data.responses:
                    print(response)
            else:
                print("Неизвестная команда.")
            if action in ("1", "2", "4", "5"):
                save(path, data)
        except (ValueError, KeyError, TypeError, OSError) as error:
            print(f"Ошибка: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
