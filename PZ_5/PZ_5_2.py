'''
Вариант 5. Задание 2.
Описать функцию DigitCountSum(K, C, S), находящую количество C цифр целого
положительного числа K, а также их сумму S (K — входной, C и S — выходные
параметры целого типа). С помощью этой функции найти количество и сумму цифр
для каждого из пяти данных целых чисел.
'''


def DigitCountSum(K):
    C = 0
    S = 0
    temp = K

    if temp == 0:
        return 1, 0

    while temp > 0:
        digit = temp % 10
        S += digit
        C += 1
        temp //= 10

    return C, S


i = 0
while i < 5:
    k = int(input(f"Введите целое положительное число {i + 1}: "))
    count, total_sum = DigitCountSum(k)
    print(f"Число: {k} -> Количество цифр: {count}, Сумма цифр: {total_sum}")
    i += 1