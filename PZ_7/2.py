'''
Дана строка-предложение на русском языке и число K (0 < K < 10).
Зашифровать строку, выполнив циклическую замену каждой буквы на букву того же регистра,
расположенную в алфавите на K-й позиции после шифруемой буквы
(например, для K = 2 «А» перейдет в «В», «а» — в «в», «Б» — в «Г», «я» — в «б» и т. д.).
Букву «ё» в алфавите не учитывать, знаки препинания и пробелы не изменять.
'''

text = input("Введите строку на русском языке: ")

while True:
    try:
        k = int(input("Введите сдвиг K (0 < K < 10): "))
        if 0 < k < 10:
            break
        print("Число K должно быть от 1 до 9!")
    except ValueError:
        print("Ошибка! Введите целое число.")

upper_ru = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
lower_ru = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
alphabet_len = len(lower_ru)

encrypted = ""
for char in text:
    if char in upper_ru:
        idx = upper_ru.find(char)
        encrypted += upper_ru[(idx + k) % alphabet_len]
    elif char in lower_ru:
        idx = lower_ru.find(char)
        encrypted += lower_ru[(idx + k) % alphabet_len]
    else:
        encrypted += char

print("Исходная строка: ", text)
print("Зашифрованная строка: ", encrypted)