from typing import Tuple


def is_gray(hex: str) -> bool:

    if (hex[0] != "#" or len(hex) != 7):
        raise Exception("Некорректная входящая строка цвета!")

    if (not is_hex(hex[1:7])):
        raise Exception("Некорректная входящая строка цвета!")

    # Серый цвет - если значения R G B равны, и не является
    # полностью белым или черным. Возможно требуется определенный отступ
    # от черного или белого, но возьмем только максимальные значения
    # Т.о. #FFFFFF и #000000 не являются серым.

    return (hex[1:3] == hex[3:5] and hex[3:5] == hex[5:7]
        and not is_00_or_FF(hex[1:3]));


def is_hex(hex):

    hex_digits = set("0123456789abcdefABCDEF")
    return all(c in hex_digits for c in hex)

def is_00_or_FF(string: str):
    return string == "FF" or string == "00"

def to_gray(hex: str) -> Tuple[int, int, int]:

    if (not is_hex(hex[1:7])):
        raise Exception("Некорректная входящая строка цвета!")

    # Ищем отличные от 00 или FF символы для приведения к серому цвету
    # Если нет, даем исключение
    if not is_00_or_FF(hex[1:3]):
        colorString = hex[1:3]
    elif not is_00_or_FF(hex[3:5]):
        colorString = hex[3:5]
    elif not is_00_or_FF(hex[5:7]):
        colorString = hex[5:7]
    else:
        raise Exception("Некорректная входящая строка цвета!")

    rValue = int(colorString, 16)

    return (rValue, rValue, rValue)
