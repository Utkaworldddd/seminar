# Задание (1, 26.11): частота встречаемости пар символов ("аа", "аб", "ав" ...).

filee = open("text.txt", "r")
content = filee.read().lower()

unique = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя '

pary = [a + b for a in unique for b in unique]                  # все возможные пары
v_texte = [content[i:i + 2] for i in range(len(content) - 1)]   # все пары из текста

chast = [[para, len([x for x in v_texte if x == para]) / len(v_texte)] for para in pary]

print(f'Всего возможных пар: {len(pary)}, встретилось: {len([c for p, c in chast if c > 0])}')
print('\n'.join([f'{p!r} : {c:.3%}' for p, c in chast if c > 0][:15]))
