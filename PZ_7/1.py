'''
Дано целое число N (1 < N < 26). Вывести N последних строчных (то есть маленьких)
букв латинского алфавита в обратном порядке (начиная с буквы «z»).
'''

while True:
    try:
        n = int(input("Введите целое число N (1 < N < 26): "))
        if 1 < n < 26:
            break
        print("Число должно быть строго между 1 и 26!")
    except ValueError:
        print("Ошибка! Введите целое число.")

result = ""
start_code = ord('z')

for i in range(n):
    result += chr(start_code - i)

print("Исходное число N:", n)
print("Результат:", result)