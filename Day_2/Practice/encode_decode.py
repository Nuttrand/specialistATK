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


import string as st


def get_chars_w_digits(key: str = 'char') -> dict:
    result = {}

    for digit in range(0, 26):
        char = st.ascii_lowercase[digit]
        str_digit = f'{digit:02d}'

        if key == 'digit':
            result[str_digit] = char
        else:
            result[char] = str_digit

    if key == 'digit':
        result['26'] = ' '
    else:
        result[' '] = '26'

    return result


def encode(string: str) -> str:
    if not isinstance(string, str):
        raise TypeError(f'need str, you give {type(string)}')

    char_dict = get_chars_w_digits()

    result = ''

    for char in string:
        if char not in st.ascii_lowercase + ' ':
            raise ValueError(f'invalid symbol: {char!r}')

        result += char_dict[char]

    return result


def decode(string: str) -> str:

    if not isinstance(string, str):
        raise TypeError(f'need str, you give {type(string)}')

    if len(string) % 2 != 0:
        raise ValueError('string length must be divisible by 2')

    if not all(char in st.digits for char in string):
        raise ValueError('string must contain only digits')

    digit_dict = get_chars_w_digits(key='digit')

    result = ''

    for i in range(0, len(string), 2):
        number = string[i:i + 2]

        if number not in digit_dict:
            raise ValueError(f'invalid digit: {number}. Allowed values: 00-26')

        result += digit_dict[number]

    return result


if __name__ == '__main__':

    encrypted = '070411111426152419071413'
    decrypted = 'hello python'

    print(f'Decode: {decode(encrypted)}')
    print(f'Encode: {encode(decrypted)}')
