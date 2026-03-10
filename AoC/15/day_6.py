#Parte 1
import numpy as np

def prende(grid,l1,l2):
    for j in range(l1[0],l2[0]+1):
        for i in range(l1[1],l2[1]+1):
            grid[i][j]=1
    return grid

def apaga(grid,l1,l2):
    for j in range(l1[0],l2[0]+1):
        for i in range(l1[1],l2[1]+1):
            grid[i][j]=0
    return grid

def cambia(grid,l1,l2):
    for j in range(l1[0],l2[0]+1):
        for i in range(l1[1],l2[1]+1):
            if grid[i][j]==0:
                grid[i][j]=1
            elif grid[i][j]==1:
                grid[i][j]=0
    return grid

data=open("input_day6.txt").read().splitlines()
dato=[]
for i in range(len(data)):
    dato.append(data[i].rsplit(" ",3))
    dato[i][1]=dato[i][1].split(",")
    dato[i][3]=dato[i][3].split(",")
    for j in range(2):
        dato[i][1][j]=int(dato[i][1][j])
    for j in range(2):
        dato[i][3][j] = int(dato[i][3][j])

tablero=np.zeros((1000,1000))
for i in range(len(dato)):
    if dato[i][0]=="turn on":
        tablero=prende(tablero,dato[i][1],dato[i][3])
    elif dato[i][0]=="turn off":
        tablero=apaga(tablero,dato[i][1],dato[i][3])
    elif dato[i][0]=="toggle":
        tablero=cambia(tablero,dato[i][1],dato[i][3])

c=0
for i in range(1000):
    for j in range(1000):
        if tablero[i][j]==1:
            c+=1
print(c)

#Parte 2
def aumenta(grid,l1,l2):
    for j in range(l1[0],l2[0]+1):
        for i in range(l1[1],l2[1]+1):
            grid[i][j]+=1
    return grid

def disminuye(grid,l1,l2):
    for j in range(l1[0],l2[0]+1):
        for i in range(l1[1],l2[1]+1):
            if grid[i][j]>0:
                grid[i][j]-=1
            else:
                grid[i][j]=0
    return grid

def duplica(grid,l1,l2):
    for j in range(l1[0],l2[0]+1):
        for i in range(l1[1],l2[1]+1):
            grid[i][j]+=2
    return grid

tablero2=np.zeros((1000,1000))
for i in range(len(dato)):
    if dato[i][0]=="turn on":
        tablero2=aumenta(tablero2,dato[i][1],dato[i][3])
    elif dato[i][0]=="turn off":
        tablero2=disminuye(tablero2,dato[i][1],dato[i][3])
    elif dato[i][0]=="toggle":
        tablero2=duplica(tablero2,dato[i][1],dato[i][3])

d=0
for i in range(1000):
    for j in range(1000):
        d+=tablero2[i][j]
print(d)