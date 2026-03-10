import numpy as np
from collections import deque
from typing import List, Tuple

#Parte 1

data=open("input_day9.txt").read().splitlines()

mosaicos=[]
for i in range(len(data)):
    mosaicos.append(data[i].split(","))
for i in range(len(data)):
    for j in range(2):
        mosaicos[i][j] = int(mosaicos[i][j])

def area(punto1, punto2):
    a=(abs(punto1[0]-punto2[0])+1)*(abs(punto1[1]-punto2[1])+1)
    return a

areas=[]
for i in range(len(mosaicos)):
    for j in range(i + 1, len(mosaicos)):
        areas.append((area(mosaicos[i],mosaicos[j]),mosaicos[i], mosaicos[j]))

areas=sorted(areas,key=lambda x: x[0])
print(areas[-1])

#Parte 2
'''
rojos=[]
verdes=[]
for i in range(len(mosaicos)):
    rojos.append(tuple(mosaicos[i]))

def signo(x: int) -> int:
    return (x > 0) - (x < 0)  # devuelve -1, 0, o 1

def segmentillo(a, b):
    ar, ac = a
    br, bc = b
    dr = signo(br - ar)
    dc = signo(bc - ac)

    pts = []
    r, c = ar, ac
    while (r, c) != (br, bc):
        r += dr
        c += dc
        pts.append((r, c))
    return pts

n=len(rojos)
for i in range(n):
    a=rojos[i]
    b=rojos[(i+1) %n]
    segmento=segmentillo(a, b)
    for p in segmento:
        if p not in rojos:
            verdes.append(p)

frontera=rojos+verdes


def coordenadas_comprimidas(lista):
    unicos = sorted(set(lista))
    mapa = {valor: idx for idx, valor in enumerate(unicos)}
    comprimidos = [mapa[x] for x in lista]
    return comprimidos, mapa

x_rs_comp , x_rs_mapa = coordenadas_comprimidas(x_rs)
y_rs_comp, y_rs_mapa = coordenadas_comprimidas(y_rs)
x_vs_comp, x_vs_mapa = coordenadas_comprimidas(x_vs)
y_vs_comp, y_vs_mapa = coordenadas_comprimidas(y_vs)

rojos_comp=list(zip(x_rs_comp, y_rs_comp))
verdes_comp=list(zip(x_vs_comp, y_vs_comp))

frontera_comp=rojos_comp+verdes_comp

max_r=max(max(x_rs),max(x_vs))+1
max_c=max(max(y_rs),max(y_vs))+1
piso=np.zeros((max_r,max_c),dtype=np.uint8)
for i in range(len(rojos)):
    piso[rojos[i][0],rojos[i][1]]=1
for i in range(len(verdes)):
    piso[verdes[i][0],verdes[i][1]]=2

def dentro(i,j,tablero):
    if tablero[i,j] != 0:
        return
    rayo=tablero[i,j+1:]
    cruces=np.isin(rayo,[1,2]).sum()
    if cruces%2==1:
        tablero[i,j]=3

for i in range(piso.shape[0]):
    for j in range(piso.shape[1]):
        dentro(i,j,piso)

areas2=[]

for i in range(len(rojos)):
    for j in range(i + 1, len(rojos)):
        r1, c1 = rojos[i]
        r2, c2 = rojos[j]
        rmin, rmax = sorted([r1,r2])
        cmin, cmax = sorted([c1,c2])
        sub=piso[rmin:rmax+1,cmin:cmax+1]
        if np.all(sub!=0):
            areas2.append((area(rojos[i],rojos[j]),rojos[i], rojos[j]))

areas2=sorted(areas2,key=lambda x: x[0])
rect=areas2[-1]

descompx={v: k for k, v in x_rs_mapa.items()}
descompy={v: k for k, v in y_rs_mapa.items()}

x1 = descompx[rect[1][0]]
x2 = descompx[rect[2][0]]
y1 = descompy[rect[1][1]]
y2 = descompy[rect[2][1]]
'''

#Ayuda ChatGPT

#!/usr/bin/env python3

from typing import List, Tuple

Point = Tuple[int, int]

INPUT_FILE = "input_day9.txt"


def read_points_from_file(filename: str) -> List[Point]:
    points: List[Point] = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            x_str, y_str = line.split(",")
            points.append((int(x_str), int(y_str)))
    return points


def build_edges(points: List[Point]):
    """
    A partir de la lista de vértices (tiles rojos) construimos
    las aristas verticales y horizontales del polígono.
    """
    vertical_edges: List[Tuple[int, int, int]] = []   # (x, y_min, y_max)
    horizontal_edges: List[Tuple[int, int, int]] = [] # (y, x_min, x_max)

    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]  # cierra el polígono

        if x1 == x2:
            # Arista vertical
            if y1 != y2:
                y_min, y_max = (y1, y2) if y1 < y2 else (y2, y1)
                vertical_edges.append((x1, y_min, y_max))
        elif y1 == y2:
            # Arista horizontal
            x_min, x_max = (x1, x2) if x1 < x2 else (x2, x1)
            horizontal_edges.append((y1, x_min, x_max))
        else:
            # Por el enunciado esto no debería pasar (polígono ortogonal).
            raise ValueError("Edge is not axis-aligned")

    return vertical_edges, horizontal_edges


def point_inside(px: float, py: float,
                 vertical_edges: List[Tuple[int, int, int]]) -> bool:
    """
    Test de punto en polígono mediante ray casting horizontal hacia la derecha.

    Contamos cuántas aristas verticales cruzan el rayo.
    Si el número de cruces es impar, el punto está dentro.
    Usamos intervalo [y_min, y_max) para evitar dobles conteos en vértices.
    """
    intersections = 0
    for vx, vy_min, vy_max in vertical_edges:
        if vx > px and vy_min <= py < vy_max:
            intersections += 1
    return (intersections % 2) == 1


def edges_intersect_rect(
    min_x: int,
    min_y: int,
    max_x: int,
    max_y: int,
    vertical_edges: List[Tuple[int, int, int]],
    horizontal_edges: List[Tuple[int, int, int]],
) -> bool:
    """
    Devuelve True si alguna arista del polígono corta el INTERIOR del rectángulo.
    El interior es (min_x, max_x) x (min_y, max_y) (rectángulo abierto).
    Las aristas que solo tocan el borde del rectángulo NO invalidan el rectángulo
    (son tiles verdes de borde).
    """

    # Aristas verticales: x = vx, y ∈ [vy1, vy2]
    for vx, vy1, vy2 in vertical_edges:
        # Para cortar el interior del rectángulo, la x ha de estar en el interior estricto:
        if min_x < vx < max_x:
            # Solapamiento estricto en y:
            if not (vy2 <= min_y or vy1 >= max_y):
                return True

    # Aristas horizontales: y = hy, x ∈ [x1, x2]
    for hy, x1, x2 in horizontal_edges:
        # Interior estricto en y:
        if min_y < hy < max_y:
            # Solapamiento estricto en x:
            if not (x2 <= min_x or x1 >= max_x):
                return True

    return False


def largest_rectangle_inside_polygon(points: List[Point]) -> int:
    vertical_edges, horizontal_edges = build_edges(points)

    best_area = 0
    n = len(points)

    # Todas las parejas de tiles rojos como esquinas opuestas del rectángulo
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            x2, y2 = points[j]

            # Misma coordenada exacta -> rectángulo degenerado de área 0
            if x1 == x2 and y1 == y2:
                continue

            # Bounding box del rectángulo (coordenadas de tiles, inclusivas)
            min_x, max_x = (x1, x2) if x1 < x2 else (x2, x1)
            min_y, max_y = (y1, y2) if y1 < y2 else (y2, y1)

            width = max_x - min_x + 1
            height = max_y - min_y + 1
            area = width * height

            # Poda temprana: si no mejora el mejor área, saltamos
            if area <= best_area:
                continue

            # Punto claramente dentro del rectángulo (no sobre el borde)
            px = min_x + 0.5
            py = min_y + 0.5

            # 1) El rectángulo tiene que estar dentro del polígono
            if not point_inside(px, py, vertical_edges):
                continue

            # 2) Ninguna arista puede cortar el interior del rectángulo
            if edges_intersect_rect(
                min_x, min_y, max_x, max_y,
                vertical_edges, horizontal_edges
            ):
                continue

            # Si ha pasado ambas pruebas, es un rectángulo válido
            best_area = area

    return best_area


def main() -> None:
    points = read_points_from_file(INPUT_FILE)
    if not points:
        print("0")
        return

    result = largest_rectangle_inside_polygon(points)
    print(result)


if __name__ == "__main__":
    main()

