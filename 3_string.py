# СТРОКИ - STRING

# word = "Python"
# print(word)

# # индексы
# print(word[0])
# print(word[3])
# print(word[-2])

# # срезы
# print(word[0:2])
# print(word[2:6])
# print(word[:3])
# print(word[3:])
# print(word[:])
# print(word[::-1])

# # word[0] = "J" #так нельзя - ошибка
# word = "Jython"
# print(word)

# # методы для строк
# text = "Hello Python"
# print(text.upper()) #верхний регистр
# print(text.lower()) #нижний регистр
# print(text.capitalize()) #первая буква заглавная
# print(text.replace("Python", "World!")) #заменить первое на второе
# print(text.count("o")) #посчитать сколько раз встречается в строке
# print(text.find("ll")) #найти индекс где встречается
# text = "  Hello Python  "
# print(text.strip()) #убрать пробелы по краям

# print(text.strip().upper())

# answer = input("Введите да или нет: ")
# if answer.lower() == "да":
#     print("Вы согласились")

# print(len(answer))

# # Экранированные последовательности
# print("Hello\nworld!") #новая строка
# print("Hello\tworld!") #табуляция
# print("Hello \"world!") #кавычки
# print("Hello \\world!") #обратный слэш



# ПРАКТИКА
# Задание - обработка текста
# Пользователь вводит предложение.
# Программа:
# 1. убирает лишние пробелы по краям
# 2. переводит текст в нижний регистр
# 3. считает количество букв "а"
# 4. заменяет все пробелы на _ 

sentence = input("Введите предложение: ")
text = sentence.strip().lower().replace(" ", "_")
count = text.count("o")
print(text)
print(count)

