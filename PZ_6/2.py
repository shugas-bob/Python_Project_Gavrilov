'''
Дан список A размера N и целые числа K и L(1<K<L<N).
Переставить в обратном порядке элементы списка,
расположенные между элементами AK и AL, включая эти элементы.
'''

N = int(input("Введите N: "))
# Генерируем список из N элементов от 1 до N
A = list(range(1, N + 1))
print("Исходный список:", *A)

K = int(input("Введите K: "))
L = int(input("Введите L: "))

left = K - 1
right = L - 1

while left < right:
  A[left], A[right] = A[right], A[left]
  left += 1
  right -= 1

print("Результат:", *A)
