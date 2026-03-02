# Ввод строк
p1 = input("Введите первую строку: ")
p2 = input("Введите вторую строку: ")

# Сохранение символов в словарь №1
counter1 = {}
for char in p1:
    if char in counter1:
        counter1[char] += 1
    else:
        counter1[char] = 1

# Сохранение символов в словарь №2
counter2 = {}
for char in p2:
    if char in counter2:
        counter2[char] += 1
    else:
        counter2[char] = 1

# Проверка совпадений
can_fit = True
for char in counter1:
    if char not in counter2 or counter1[char] > counter2[char]:
        can_fit = False
        break

# Ответ
if can_fit:
    print("Совпадение")
else:
    print("Нет Совпадений")