# ЦИКЛЫ - FOR WHILE

# WHILE
# count = 1
# while count <= 5:
#     print(count)
#     # count = count + 1
#     count += 1

# FOR
# range(старт, конец, шаг)
# for i in range(5):
#     print(i)

# for i in range(3, 31, 3):
#     print(i)

# break and continue
# while True:
#     number = int(input("Введите число: "))
#     if number == 0:
#         print("zero")
#         break
#     print(f"Вы ввели число {number}")

# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)


# # угадай число - мини-задача
# secret_number = 77
# while True:
#     number = int(input('Угадайте число от 1 до 100: '))
#     if number == secret_number:
#         print("Вы угадали число!")
#         break
#     elif number > secret_number:
#         print("Наше число меньше")
#     else:
#         print('Наше число больше')


# print(1 + 2 + 3 + 4 + 5)
# total = 0
# for i in range(6):
#     # total = total + i
#     total += i
#     print(total)
# print(total)

# найти факториал числа - произведение чисел от 1 до N

import random

one = 0
two = 0
for i in range(100000):
    num = random.randint(1, 10)
    if num == 1:
        one += 1
    elif num == 2:
        two += 1
print(one)
print(two)