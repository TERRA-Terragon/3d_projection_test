import time

W, H = 80, 40

vertex = [
    (0.1, 0.1, 0.0),
    (0.2, 0.2, 0.0),
    (0.3, 0.3, 0.0),
          ]

buf = [[' '] * W for _ in range(H)]                     #экран

def skreen_pos_transfort(p_x: float,p_y:float):         #позиция вывода на экране
    point_x = int((p_x * 0.5 + 0.5) * W)                # позиция x
    point_y = int((1.0 - (p_y * 0.5 + 0.5)) * H)        # позиция y
    return (point_x, point_y)

def draw(pos:tuple):
    if 0 <= pos[0] < W and 0 <= pos[1] < H:
        buf[pos[1]][pos[0]] = '*'
    for row in buf:
        print(''.join(row))

for vetx in vertex:                                    #отрисовка всех вертексов
    draw(skreen_pos_transfort(vetx[0], vetx[1]))

time.sleep(3)
