import numpy as np


# Задание 1. Создание векторов и матриц
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("Задание 1")
print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)


# Задание 2. Индексы и срезы в векторе
print("\nЗадание 2")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("Обратный порядок:", hours[::-1])


# Задание 3. Строки и столбцы таблицы
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("\nЗадание 3")
print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
central_fragment = temperatures[:2, 1:3]
print("Центральный фрагмент:\n", central_fragment)
print("Форма центрального фрагмента:", central_fragment.shape)


# Задание 4. Прямоугольные срезы
matrix = np.arange(1, 26).reshape(5, 5)

print("\nЗадание 4")
first_three_rows = matrix[:3, :]
print("Первые три строки:\n", first_three_rows)
print("Форма:", first_three_rows.shape)
last_two_rows = matrix[-2:, :]
print("Последние две строки:\n", last_two_rows)
print("Форма:", last_two_rows.shape)
first_two_columns = matrix[:, :2]
print("Первые два столбца:\n", first_two_columns)
print("Форма:", first_two_columns.shape)
rectangle = matrix[1:4, 2:5]
print("Строки 1–3, столбцы 2–4:\n", rectangle)
print("Форма:", rectangle.shape)
corner = matrix[-2:, -2:]
print("Правый нижний блок 2×2:\n", corner)
print("Форма:", corner.shape)


# Задание 5. Изменение массива с помощью срезов
print("\nЗадание 5")
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
print("Пример с вектором:", vector)

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
print("Пример с матрицей:\n", small_matrix)

# .copy() создаёт независимый массив: изменения копии не затронут hours.
# При changed_hours = hours обе переменные ссылались бы на один массив.
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1
print("Изменённый hours:", changed_hours)
print("Исходный hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print("Изменённая матрица:\n", changed_matrix)
print("Исходная матрица:\n", matrix)


# Задание 6. Изменение формы
numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

# reshape(3, 4) работает: 3 * 4 = 12 — столько элементов в numbers.
# reshape(5, 3) вызовет ошибку: нужно 15 элементов, а в массиве только 12.
print("\nЗадание 6")
print("Форма numbers:", numbers.shape)
print("Форма table:", table.shape)
print("Форма transposed:", transposed.shape)
