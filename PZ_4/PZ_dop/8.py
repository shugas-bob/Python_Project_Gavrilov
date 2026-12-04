'''
8. Даны два целых числа A и B (A < B). Найти сумму всех целых чисел от A до B включительно (использовать оператор цикла).
'''
a = int(input("Введите целое число A: "))
b = int(input("Введите целое число B (B > A): "))

total_sum = 0
current = a

while current <= b:
    total_sum += current
    current += 1

print(f"Сумма чисел от {a} до {b} включительно: {total_sum}")