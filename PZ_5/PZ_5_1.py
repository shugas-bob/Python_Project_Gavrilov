'''
Вариант 5. Задание 1.
С помощью функций получить вертикальную и горизонтальную линии.
Линия проводится многократной печатью символа.
Заключить слово в рамку из полученных линий.
'''


def horizontal_line(length, char='-'):
    line = ""
    i = 0
    while i < length:

        line += char
        i += 1
    return line


def frame_word(word, border_h='-', border_v='|'):
    length = len(word) + 4
    top_bottom = horizontal_line(length, border_h)
    middle = f"{border_v} {word} {border_v}"

    print(top_bottom)
    print(middle)
    print(top_bottom)


text = input("Введите слово: ")
frame_word(text)