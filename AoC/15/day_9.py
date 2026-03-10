#Parte 1
from itertools import permutations
from math import factorial

data=open("input_day9.txt").read().splitlines()
datos=[]
for i in range(len(data)):
    datos.append(data[i].split(" "))
lugares=[]
for i in range(len(datos)):
    lugares.append(datos[i][0])
    lugares.append(datos[i][2])
lugares=list(set(lugares))
rutas={}
distancias={}
for i in range(len(datos)):
    rutas[i]=(datos[i][0],datos[i][2])
    distancias[i]=int(datos[i][4])

# def cuantas_rutas(lugar):
#     c=0
#     for i in range(len(rutas)):
#         if lugar in rutas[i]:
#             c+=1
#     return c
#
#  for i in lugares:
#    print(cuantas_rutas(i))

caminos = [list(p) for p in permutations(lugares)]
def dist_camino(camino):
    d=0
    for i in range(0,len(camino)-1):
        for j in range(len(rutas)):
            if (camino[i],camino[i+1])== rutas[j]:
                d+=distancias[j]
            elif (camino[i+1],camino[i]) == rutas[j]:
                d+=distancias[j]
    return d

ruta_dist={}
for i in range(len(caminos)):
    ruta_dist[str(caminos[i])]=dist_camino(caminos[i])

min_ruta=min(ruta_dist,key=ruta_dist.get)
min_dist=min(ruta_dist.values())

max_ruta=max(ruta_dist,key=ruta_dist.get)
max_dist=max(ruta_dist.values())

print(min_ruta)
print(min_dist)
print(max_ruta)
print(max_dist)