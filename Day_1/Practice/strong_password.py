"""
Задача №1
Вход:
Пользователь должен ввести 'правильный' пароль, состоящий из:
цифр, букв латинского алфавита(строчные и прописные) и
специальных символов  special = '_!@#$%^&'.
Всего 4 набора различных символов.
В пароле обязательно должен быть хотя бы один символ из каждого набора.
Длина пароля от 8(мин) до 15(макс) символов включительно.
Максимальное количество попыток ввода неправильного пароля - 5.
Каждый раз выводим номер попытки.
Желательно выводить пояснение, почему пароль не принят и
что нужно исправить.

* Добавить проверку, что в пароле только символы из 4-х наборов.

Как вариант:
check_password('some string') -> tuple[bool, str]
(True, reasons)
(False, reasons)


Оформить решения в виде модуля

import string as st
st.digits
st.ascii_lowercase
st.ascii_uppercase
special = '_!@#$%^&'

Выход:
пароль подходит / не подходит

Пример:
пароль подходит -> o58anuahaunH!
пароль подходит -> aaaAAA111!!!
пароль не подходит -> saucacAusacu8
"""

import string as st
st.digits
st.ascii_lowercase
st.ascii_uppercase
special = '_!@#$%^&'

def check_password(password: str) -> tuple[bool, str]:
    reasons = []
    if len(password) < 8:
       return False, f"Длина пароля {len(password)} меньше 8"
    if len(password) > 15:
       return False, f"Длина пароля {len(password)} больше 15"

    allowed = set(st.digits + st.ascii_lowercase + st.ascii_uppercase + special) #слепим все допустимые варианты в одну массу
    invalid = []
    for c in password:
        if c not in allowed:
            invalid.append(c) 
    if invalid:
        return False, f"Недопустимые символы: {invalid}" #у меня не хватило сил догадаться как грамотно слепить в одну массу повторяющиеся запрещенные символы. К примеру много знаком +++ будут отображаться отдельно. 

    has_digit = any(c in st.digits for c in password) #проверяем есть ли хотябы один подходящий под условие символ
    has_lower = any(c in st.ascii_lowercase for c in password)
    has_upper = any(c in st.ascii_uppercase for c in password)
    has_special = any(c in special for c in password)  

    if not has_digit:
        return False, "Необходимо добавить цифры (0-9)"
    if not has_lower:
        return False, "Необходимо добавить хотя бы одну строчную букву (a-z)"
    if not has_upper:
        return False, "Необходимо добавить хотя бы одну прописную букву (A-Z)"
    if not has_special:
        return False, f"Необходимо добавить хотя бы один специальный символ ({special})"

    return True, "Пароль подходит"

def main():
    max_attempts = 5

    for attempt in range(1, max_attempts + 1):
        print(f"\nПопытка №{attempt} из {max_attempts}")
        password = input("Введите пароль: ")

        true, reason = check_password(password)

        if true:
            print(f"Пароль подходит -> {password}")
            return
        else:
            print(f"Пароль не подходит -> {password}")
            print(f"Причина: {reason}")

    print("\nВы исчерпали все попытки")


if __name__ == "__main__":
    main()