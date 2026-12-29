import time
import sys
import os
import subprocess

import math

W, H = 80, 40
ASPECT = W / H
DEBUG = False
func_x = 0.0
count_object_drawed = set()
class Point:
    def __init__(self,x,y,z):
        self.x = x
        self.y = y
        self.z = z
    def __add__(self, other):
        if isinstance(other, Point):
            return Vector(self.x + other.x, self.y + other.y, self.z + other.z)
        if isinstance(other, Vector):
            return Point(self.x + other.x, self.y + other.y, self.z + other.z)
    def __sub__(self, other):
        if isinstance(other, Point):
            return Point(self.x - other.x, self.y - other.y, self.z - other.z)
        if isinstance(other, Vector):
            return Point(self.x - other.x, self.y - other.y, self.z - other.z)
    def se(self):
        return (f"*({self.x},{self.y},{self.z})")
class Vector:
    def __init__(self,x,y,z):
        self.x = x
        self.y = y
        self.z = z
    def __add__(self, other : "vector"):
        if isinstance(other, Point):
            return Vector(self.x + other.x, self.y + other.y, self.z + other.z)
        if isinstance(other, Vector):
            return Point(self.x + other.x, self.y + other.y, self.z + other.z)
    def __sub__(self, other: "point"):
        if isinstance(other, Point):
            return Point(self.x - other.x, self.y - other.y, self.z - other.z)
        if isinstance(other, Vector):
            return Point(self.x - other.x, self.y - other.y, self.z - other.z)
    def se(self):
        return (f"Vec({self.x},{self.y},{self.z})")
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
    vertex(0.0, 0.2, 0.0)

]

def add_to_func(x:float)->float:
    x=float(f"{x:.1f}")
    if x>=1.0:
        x=0.0
    elif ((x * 0.5 + 0.5) * W)<80:
        x+=0.1
    else:
        # raise Exception(f"func_x or func_y went beyond the screen, W or H")
        # print(f"func_x or func_y went beyond the screen, W or H")
        pass
    # print(x)
    return x
def clear_screen():
    # subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)
    sys.stdout.write('\033[H')
    sys.stdout.flush()
def skreen_pos_transfort(p_x: float,p_y:float):         #позиция вывода на экране
    point_x = int((p_x * 0.5 + 0.5) * W)                # позиция x
    point_y = int((1.0 - (p_y * 0.5 + 0.5)) * H)        # позиция y
    if  DEBUG:
        print(f"vertex_pos:{point_x} {point_y}",end=" |")
    return (point_x, point_y)

def draw_in_buffer(pos :tuple):
    if 0 <= pos[0] < W and 0 <= pos[1] < H:
        buf[pos[1]][pos[0]] = '*'
        count_object_drawed.add(pos)
    else:
        pass
def draw_on_screen():
    global buf
    sys.stdout.write('\033[H')
    for row in buf:
        sys.stdout.write(''.join(row) + '\n')
    sys.stdout.flush()

# while True:
#     buf = [[' '] * W for _ in range(H)]                         #экран
#     func_x=add_to_func(func_x)
#     # print(f"func sin = {math.sin(func_x):.4f}")
#     # print(f"list of active vertex :{len(count_object_drawed)}")
#     for vetx in vert_list:                                    #отрисовка всех вертексов
#         vetx.func_x(func_x)
#         draw_in_buffer(skreen_pos_transfort(vetx.x, vetx.y))
#     draw_on_screen()
#
#     time.sleep(250 / 1000) #время отрисовки кадра
#     count_object_drawed.clear()
#     # clear_screen()

# print(Point(1,2,3).se())
point1 = Point(1,2,1)
point2 = Point(0,4,4)
vector1 = Vector(2,0,0)
vector2 = (point1+point2)
vector1 = (vector1+vector2)
print((point1+vector1).se())
print((point2+vector2).se())

