'''
4. Найти и вывести на экран S = 1! + 2! + 3! + 4! + ... + n! (n > 1).
'''
n = int(input("Введите целое число n (n > 1): "))

total_sum = 0
fact = 1
i = 1

while i <= n:
    fact *= i
    total_sum += fact
    i += 1

print(f"Сумма факториалов S = {total_sum}")