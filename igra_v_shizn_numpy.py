import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


class Pole:
    def __init__(self, widht, height, zhivyh):
        self.widht = widht
        self.height = height
        self.kletki = np.zeros((height, widht), dtype=int)

        indeksy = np.random.choice(widht * height, zhivyh, replace=False)
        self.kletki[indeksy // widht, indeksy % widht] = 1

    def sosedi(self):
        n = np.zeros_like(self.kletki)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                n = n + np.roll(self.kletki, (dy, dx), axis=(0, 1))
        return n

    def takt(self):
        n = self.sosedi()
        self.kletki = ((n == 3) | ((self.kletki == 1) & (n == 2))).astype(int)

    def skolko_zhivyh(self):
        return self.kletki.sum()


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
