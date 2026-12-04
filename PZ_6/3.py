'''
Дан список размера N.
Обнулить все его локальные максимумы (то есть числа, большие своих соседей)
'''

import random

while True:
    try:
        n = int(input("Введите размер списка N (N >= 3): "))
        if n >= 3:
            break
        print("Для поиска соседей нужно минимум 3 элемента.")
    except ValueError:
        print("Ошибка! Введите целое число.")

a = [random.randint(1, 50) for _ in range(n)]
print("Исходный список: ", a)

max_indices = []
for i in range(1, n - 1):
    if a[i] > a[i - 1] and a[i] > a[i + 1]:
        max_indices.append(i)

for idx in max_indices:
    a[idx] = 0

print("Результирующий список:", a)
