"""
Задача №1
1.1 Написать программу, которая расшифрует строку.
Каждая символ - это две цифры. Отчет с 00 -> 'a', 01 -> 'b' и до 25 -> 'z',
26 - это пробел, он не входит в набор букв
Вход: строка из цифр. Выход: Текст.

1.2 Реализовать и расшифровку и зашифровку через функции
In/Out: '070411111426152419071413' <-> Out/In: 'hello python'

1.3 Добавить обработку неправильных входных данных.

1.4 Написать тесты для отработки корректных и некорректных данных.

"""

import unittest
import encode_decode as ed


class TestEncodeDecode(unittest.TestCase):

    def test_decode(self):

        self.assertEqual(
            ed.decode('070411111426152419071413'),
            'hello python'
        )

    def test_encode(self):

        self.assertEqual(
            ed.encode('hello python'),
            '070411111426152419071413'
        )

    def test_single_character(self): #отдельные символы

        test_cases = [
            ('00', 'a'),
            ('02', 'c'),
            ('25', 'z'),
            ('26', ' ')
        ]

        for code, expected in test_cases:
            with self.subTest(code=code):
                self.assertEqual(ed.decode(code), expected)

    def test_all_alphabet(self): #алфаыит

        alphabet = 'abcdefghijklmnopqrstuvwxyz'

        codes = ''.join([f'{i:02d}' for i in range(26)])

        self.assertEqual(ed.decode(codes), alphabet)
        self.assertEqual(ed.encode(alphabet), codes)

    def test_empty_string(self): #пробел

        self.assertEqual(ed.encode(''), '')
        self.assertEqual(ed.decode(''), '')

    def test_wrong_symbols_encode(self): #некорректные символы для шифровки

        test_cases = [
            'Hello',
            'hello!',
            'hello123',
            'привет',
            'hello_world'
        ]

        for value in test_cases:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    ed.encode(value)

    def test_wrong_symbols_decode(self): #Некорректные символы для расшифровки

        test_cases = [
            'hello',
            '12ab',
            '12 34',
            '12-34',
        ]

        for value in test_cases:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    ed.decode(value)

    def test_out_of_range(self): #недопустимые коды

        test_cases = [
            '27',
            '99',
            '50',
        ]

        for value in test_cases:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    ed.decode(value)

if __name__ == '__main__':
    unittest.main(verbosity=2)
