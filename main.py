import time
import sys
import os
import subprocess

import math

W, H = 80, 40

func_x = 0.0
count_object_drawed = set()
class vertex:
    def __init__(self,x:float,y:float,z:float):
        self.x=x
        self.y=y
        self.z=z
    def info(self):
        print(f"{type(self)} Pos:{self.x} {self.y} {self.z}")
    def func_x(self,a):
        self.x=a

vert_list = [
    vertex(0.0, 0.0, 0.0),
    vertex(0.0, 0.1, 0.0),
    vertex(0.0, 0.2, 0.0),
    vertex(0.0, 0.3, 0.0),
    vertex(0.0, 0.4, 0.0),
    vertex(0.0, 0.5, 0.0),
    vertex(0.0, 0.7, 0.0),
    vertex(0.0, 0.8, 0.0),
    vertex(0.0, 0.9, 0.0),
    vertex(0.0, 1.0, 0.0),
    vertex(0.0, 1.1, 0.0),
    vertex(0.0, 1.2, 0.0),
    vertex(0.0, 1.3, 0.0),
    vertex(0.0, 1.4, 0.0),
    vertex(0.0, 1.5, 0.0),
    vertex(0.0, 1.6, 0.0),
    vertex(0.0, 1.7, 0.0),
    vertex(0.0, 1.8, 0.0),
    vertex(0.0, 1.9, 0.0),
    vertex(0.0, 2.0, 0.0),

]

def add_to_func(x:float)->float:
    if x>2.0:
        x=0.0
    elif ((x * 0.5 + 0.5) * W)<80:
        x+=0.1
        print(f"{x:.1f}")
    else:
        # raise Exception(f"func_x or func_y went beyond the screen, W or H")
        print(f"func_x or func_y went beyond the screen, W or H")
        pass
    return x
buf = [[' '] * W for _ in range(H)]                     #экран
def clear_screen():
    # subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)
    print("\033")
def skreen_pos_transfort(p_x: float,p_y:float):         #позиция вывода на экране
    point_x = int((p_x * 0.5 + 0.5) * W)                # позиция x
    point_y = int((1.0 - (p_y * 0.5 + 0.5)) * H)        # позиция y

    print(f"->>>>>{point_x} {point_y}")
    return (point_x, point_y)

def draw_in_buffer(pos :tuple):
    if 0 <= pos[0] < W and 0 <= pos[1] < H:
        buf[pos[1]][pos[0]] = '*'
def draw_on_screen():
    global buf
    for row in buf:
        print(''.join(row))
    buf = [[' '] * W for _ in range(H)]



while True:
    func_x=add_to_func(func_x)
    print( f"func sin = {math.sin(func_x):.4f} ")
    print(f"list of active vertex :{count_object_drawed}")
    for vetx in vert_list:                                    #отрисовка всех вертексов
        vetx.func_x(func_x)
        draw_in_buffer(skreen_pos_transfort(vetx.x, vetx.y))
    draw_on_screen()

    time.sleep(500 / 1000)
    clear_screen()




