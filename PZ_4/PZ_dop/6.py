'''
6. Ввести N чисел. Посчитать и вывести количество чисел равных нулю.
'''

kol = int(input("Введите кол-во чисел: "))

i = 0
summ = 0
while i < kol:
    num = int(input("Введите число: "))
    if num == 0:
        summ += 1
    i += 1
print(summ)