# LIST - СПИСКИ

# список хранит разные типы данных
# data = ["Viktor", 28, 185.5, True]

# students = ["Андрей", "Миран", "Руслан", "Марк", "Артем"]
# print(students)

# # обращение по индексу
# print(students[0])
# print(students[-1])
# print(students[len(students) - 1])

# # срезы списка
# print(students[1:4])
# print(students[:4])
# print(students[1:])
# print(students[::-1])

# # изменение элементов
# numbers = [1, 2, 3, 6, 5, 4]
# numbers[0] = 10
# print(numbers)

# # основные методы списков
# numbers.append(4)
# print(numbers)
# numbers.insert(0, 110)
# print(numbers)
# numbers.index(5)
# print(numbers)
# numbers.remove(10)
# print(numbers)
# numbers.pop(0)
# print(numbers)
# numbers.sort()
# print(numbers)
# numbers.sort(reverse=True)
# print(numbers)
# numbers.reverse()
# print(numbers)
# numbers.clear()
# print(numbers)

# # функции для списков
# numbers = [1, 2, 3, 6, 5, 4]

# print(len(numbers))
# print(max(numbers))
# print(min(numbers))
# print(sum(numbers))

# print(5 in numbers)
# print(100 in numbers)

# цикл + список
# numbers = [1, 2, 3, 6, 5, 4]
# for num in [1, 2, 3, 6, 5, 4]:
#     print(num)

# summa = 0
# for num in numbers:
#     # summa = summa + num
#     summa += num
# print(summa)

# # генератор списка
# nums = []
# for i in range(1, 6):
#     nums.append(i)
# print(nums)

# # короткий вариант генератора
# numbers = [i for i in range(1, 11)]
# print(numbers)

# # короткий вариант генератора с условием
# numbers = [i for i in range(1, 21) if i % 2 == 0]
# print(numbers)


# ПРАКТИКА
# Задание 1 - оценки
# Есть список:
grades = [5, 4, 3, 5, 4, 5, 3]
# Программа должна вывести:
# количество оценок
# среднюю оценку
# максимальную оценку
# минимальную оценку

# Задание 2 - покупки
# Создать список с 3 продуктами
# Добавить 2 новых продукта
# Удалить один старый
# Вывести все элементы списка через цикл

# Задание 3 - поиск числа
# Пользователь вводит число
# Есть список, программа должна определить, есть ли число в списке
# и вернуть индекс числа если оно там есть