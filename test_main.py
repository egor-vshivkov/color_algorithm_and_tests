import unittest
from main import sort_by_color, parse_objects


class TestSortByColor(unittest.TestCase):
    """Тесты функции сортировки"""

    def test_example(self):
        """Проверка положительного сценария"""
        objects = ['С', 'С', 'З', 'С', 'К', 'К', 'З', 'З', 'З', 'К', 'К', 'С', 'З', 'С', 'С', 'К', 'З']
        result = sort_by_color(objects, ['З', 'С', 'К'])
        expected = ['З', 'З', 'З', 'З', 'З', 'З', 'С', 'С', 'С', 'С', 'С', 'С', 'К', 'К', 'К', 'К', 'К']
        self.assertEqual(result, expected)

    def test_empty(self):
        """Проверка пустого списка — должен вернуть пустой список"""
        self.assertEqual(sort_by_color([], ['К', 'З', 'С']), [])

    def test_one_element(self):
        """Один объект — функция должна работать (программа требует минимум 3)"""
        objects = ['К']
        result = sort_by_color(objects, ['К', 'З', 'С'])
        self.assertEqual(result, ['К'])

    def test_only_two_colors(self):
        """Только два цвета в объектах — функция должна работать"""
        objects = ['К', 'З', 'К', 'З']
        result = sort_by_color(objects, ['К', 'З', 'С'])
        self.assertEqual(result, ['К', 'К', 'З', 'З'])

    def test_order_rgb(self):
        """Проверка порядка К < З < С (красный, зелёный, синий)"""
        objects = ['С', 'З', 'К', 'С', 'З', 'К']
        self.assertEqual(sort_by_color(objects, ['К', 'З', 'С']), ['К', 'К', 'З', 'З', 'С', 'С'])

    def test_order_brg(self):
        """Проверка порядка С < К < З (синий, красный, зелёный)"""
        objects = ['З', 'К', 'С', 'З', 'К', 'С']
        self.assertEqual(sort_by_color(objects, ['С', 'К', 'З']), ['С', 'С', 'К', 'К', 'З', 'З'])


class TestParseObjects(unittest.TestCase):
    """Тесты функции парсинга ввода"""

    def test_space_separated(self):
        """Ввод через пробел: 'К З С' -> ['К', 'З', 'С']"""
        result = parse_objects("К З С")
        self.assertEqual(result, ['К', 'З', 'С'])

    def test_no_spaces(self):
        """Слитный ввод: 'КЗС' -> ['К', 'З', 'С']"""
        result = parse_objects("КЗС")
        self.assertEqual(result, ['К', 'З', 'С'])

    def test_mixed_case(self):
        """Разный регистр: 'кзс' -> ['К', 'З', 'С']"""
        result = parse_objects("кзс")
        self.assertEqual(result, ['К', 'З', 'С'])

    def test_long_string(self):
        """Длинная строка (17 объектов)"""
        result = parse_objects("ССЗСККЗЗЗККСЗССКЗ")
        expected = ['С', 'С', 'З', 'С', 'К', 'К', 'З', 'З', 'З', 'К', 'К', 'С', 'З', 'С', 'С', 'К', 'З']
        self.assertEqual(result, expected)


# Запуск всех тестов одновременно
if __name__ == '__main__':
    unittest.main()
