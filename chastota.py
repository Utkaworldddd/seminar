# Задание (0,5, 24.11): частота встречаемости символов, только списковые включения.

filee = open("text.txt", "r")
content = filee.read().lower()

unique = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя, .!?0123456789'
# print(unique[0])

chast = [[cymbol, len([x for x in content if x == cymbol]) / len(content)] for cymbol in unique]

print([f'{cymbl} : {chst:.2%}' for cymbl, chst in chast])
