unique = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя '
pary = [a + b for a in unique for b in unique]


def chastoty(fname):
    content = open('texts/' + fname).read().lower()
    v_texte = [content[i:i + 2] for i in range(len(content) - 1)]
    return [v_texte.count(para) / len(v_texte) for para in pary]


def raznica(x, y):
    itog = 0
    for i in range(len(x)):
        itog = itog + abs(x[i] - y[i])
    return itog


def maxx(x, y):
    return max(abs(x[i] - y[i]) for i in enumerate(x) )

prestuplenie = chastoty('dostoevsky_0060.txt')
idiot = chastoty('dostoevsky_0070.txt')
karenina = chastoty('tolstoy_0080.txt')

svoi = raznica(prestuplenie, idiot)
chuzhoi_1 = raznica(prestuplenie, karenina)
chuzhoi_2 = raznica(idiot, karenina)

print(f"Достоевский - Достоевский : {svoi:.2%}")
print(f"Достоевский - Толстой : {chuzhoi_1:.2%}")
print(f"Достоевский - Толстой : {chuzhoi_2:.2%}")

if svoi < chuzhoi_1 and svoi < chuzhoi_2:
    print('True')
else:
    print('False')

print()
print(f'Достоевский - Достоевский : {maxx(prestuplenie, idiot):.2%}')
print(f'Достоевский - Толстой : {maxx(prestuplenie, karenina):.2%}')
print(f'Достоевский - Толстой : {maxx(idiot, karenina):.2%}') 
