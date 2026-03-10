#Parte 1

import copy
#Cargar input
data=open("input_day4.txt").read().splitlines()
#Convertir a red
datos=[]
for i in range(len(data)):
    datos.append([d for d in data[i]])
#Convertir a ceros y unos
for i in range(len(datos)):
    for j in range(len(datos[0])):
        if datos[i][j] == ".":
            datos[i][j]=0
        else:
            datos[i][j]=1

#Agregar marco
def agregar_marco(red):
    l1=len(red)
    red = [[0] * l1] + red + [[0] * l1]
    l=len(red)
    for i in range(l):
        red[i].append(0)
        red[i].insert(0,0)

    return red

#Calcular vecinos
def vecinos(tablero,renglon,columna):
    c=0
    l1=len(tablero[0]) #número de columnas
    l2=len(tablero) #número de renglones
    c=tablero[renglon-1][columna-1]+tablero[renglon-1][columna]+tablero[renglon-1][columna+1]+tablero[renglon][columna-1]+tablero[renglon][columna+1]+tablero[renglon+1][columna-1]+tablero[renglon+1][columna]+tablero[renglon+1][columna+1]
    return c

datos=agregar_marco(datos)

def accesibles(marco):
    renglones=len(marco)
    columnas=len(marco[0])
    v=0
    for i in range(1,renglones-1):
        for j in range(1,columnas-1):
            if marco[i][j]==1 and vecinos(marco,i,j)<4:
                v+=1
    return v

print(accesibles(datos))

#Parte 2
def despejado(marco):
    renglones = len(marco)
    columnas = len(marco[0])
    marco2 = copy.deepcopy(marco)
    for i in range(1, renglones - 1):
        for j in range(1, columnas - 1):
            if marco[i][j] == 1 and vecinos(marco, i, j) < 4:
                marco2[i][j] = 0
    return marco2

v=0
c=True
while c:
    v += accesibles(datos)
    datos=despejado(datos)
    if accesibles(datos) == 0:
        c=False
print(v)





