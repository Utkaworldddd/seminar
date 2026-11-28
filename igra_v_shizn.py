import random
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


class Pole:
    def __init__(self, widht, height, zhivyh):
        self.widht = widht
        self.height = height
        self.kletki = [[0 for x in range(widht)] for y in range(height)]

        for i in random.sample(range(widht * height), zhivyh): #разные индексы
            self.kletki[i // widht][i % widht] = 1

    def sosedi(self, x, y):
        n = 0
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue                  
                yy = (y + dy) % self.height   
                xx = (x + dx) % self.widht 
                n = n + self.kletki[yy][xx]   
        return n

    def pravilo(self, zhivaya, n):
        if zhivaya == 0 and n == 3:
            return 1               
        if zhivaya == 1 and (n < 2 or n > 3):
            return 0                 
        return zhivaya               

    def takt(self):
        self.kletki = [[self.pravilo(self.kletki[y][x], self.sosedi(x, y))
                    for x in range(self.widht)]
                    for y in range(self.height)]

    def skolko_zhivyh(self):
        return sum([sum(row) for row in self.kletki])


pole = Pole(60, 40, 700)

fig, ax = plt.subplots()
kartinka = ax.imshow(pole.kletki, cmap='binary')
ax.set_xticks([])
ax.set_yticks([])

def kadr(nomer):
    ax.set_title(f'такт {nomer}    живых: {pole.skolko_zhivyh()}')
    kartinka.set_data(pole.kletki)
    pole.takt()
    return [kartinka]

nim = FuncAnimation(fig, kadr, interval=100, blit=False,
                         cache_frame_data=False)
plt.show()
