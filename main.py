import os

os.system('color')


def sort_by_color(objects, order):
    """Сортирует объекты по цвету согласно заданному порядку"""
    return sorted(objects, key=lambda x: order.index(x))


def parse_objects(user_input):
    """Преобразует ввод в список объектов. Поддерживает ввод через пробел или слитно"""
    user_input = user_input.strip()

    if ' ' not in user_input:
        return list(user_input.upper())
    else:
        return user_input.upper().split()


def print_colored(text):
    """Выводит результат с цветными буквами К, З, С"""
    colors = {
        'К': '\033[91m',  # Красный
        'З': '\033[92m',  # Зелёный
        'С': '\033[94m',  # Синий
    }
    reset = '\033[0m'

    for char in text:
        if char in colors:
            print(f"{colors[char]}{char}{reset}", end='')
        else:
            print(char, end='')
    print()


def main():
    print("\n" + "=" * 50)
    print("СОРТИРОВКА ПО ЦВЕТАМ (К, З, С)")
    print("=" * 50)

    # Диалог с пользователем о создании набора объектов
    objects = []
    while True:
        user_input = input("\nЗадайте набор объектов К З С в любом порядке (через пробел или слитно): ").strip()

        if not user_input:
            print("Ошибка! Вы ничего не ввели. Попробуйте снова.")
            continue

        objects = parse_objects(user_input)

        if len(objects) < 3:
            print("Ошибка! Нужно ввести минимум 3 объекта")
            continue

        error = False
        for obj in objects:
            if obj not in ['К', 'З', 'С']:
                print(f"Ошибка! '{obj}' - неизвестный цвет. Используйте только К, З, С")
                error = True
                break

        if not error:
            break

    # Диалог с пользователем о сортировке объектов
    order = []
    while True:
        user_input = input("Задайте порядок цветов (через пробел или слитно): ").strip()

        if not user_input:
            print("Ошибка! Вы ничего не ввели. Попробуйте снова.")
            continue

        order = parse_objects(user_input)

        if len(order) != 3:
            print("Ошибка! Нужно ввести ровно 3 цвета")
            continue

        error = False
        for color in order:
            if color not in ['К', 'З', 'С']:
                print(f"Ошибка! '{color}' - неизвестный цвет. Используйте только К, З, С")
                error = True
                break

        if error:
            continue

        if len(set(order)) != 3:
            print("Ошибка! Все три цвета должны быть разными (К, З, С в любом порядке)")
            continue

        break

    # Вывод результата сортировки
    result = sort_by_color(objects, order)
    result_str = ''.join(result)

    print("\n" + "-" * 50)
    print("РЕЗУЛЬТАТ СОРТИРОВКИ:")
    print("  ", end='')
    print_colored(result_str)
    print("-" * 50)


# Запуск программы и запрос на повторный запуск программы
if __name__ == "__main__":
    while True:
        main()
        again = input("\nПопробуем ещё раз? (да/нет): ").lower().strip()
        if again not in ['да', 'yes', 'д', 'y']:
            print("\nДо свидания!")
            break
