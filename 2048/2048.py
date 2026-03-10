#Juego 2048 creado por Andrés Ahumada Gómez, el 20 de mayo del 25
# _*_ coding: utf-8 _*_

import numpy as np
import random as rdm
import tkinter as tk


#Funciones del juego
def tablero(tamaño):
    tablero = np.zeros((tamaño,tamaño))
    return tablero

def genera_numero(tablero):
    posiciones=[]
    tablero=tablero.copy()
    for i in range(tablero.shape[1]):
        for j in range(tablero.shape[1]):
            if tablero[i,j]==0:
                posiciones.append((i,j))
    if len(posiciones)>0:
        N=rdm.randint(0,len(posiciones)-1)
        dos_o_cuatro=rdm.sample([2,4],1)[0]
        posicion=posiciones[N]
        tablero[posicion[0],posicion[1]]=dos_o_cuatro
    return tablero

def actualiza_renglon(renglon):
    renglon=renglon.copy()
    i=0
    while i<len(renglon)-1:
        if renglon[i]==renglon[i+1]:
            renglon[i]*=2
            renglon[i+1]=0
            i+=2
        else:
            i+=1
    z=1
    while z<len(renglon):
        for j in range(len(renglon)-1):
            if renglon[j]==0 and renglon[j+1]!=0:
                renglon[j]=renglon[j+1]
                renglon[j+1]=0
        z+=1
    return renglon

def mueve_izquierda(tablero):
    tablero=tablero.copy()
    for k in range(tablero.shape[1]):
        tablero[k]=actualiza_renglon(tablero[k])
    return tablero

def mueve_derecha(tablero):
    tablero=tablero.copy()
    tablero=np.flip(mueve_izquierda(np.flip(tablero,axis=1)),axis=1)
    return tablero

def mueve_arriba(tablero):
    tablero=tablero.copy()
    tablero=mueve_izquierda(tablero.T).T
    return tablero

def mueve_abajo(tablero):
    tablero=tablero.copy()
    mueve_derecha(tablero.T).T
    return tablero


# matriz = np.array([[2, 2, 2,2,8,0],
#                    [4, 2, 2,0,0,0],
#                    [2, 8, 8,2,2,0],
#                    [0,0,0,2,0,0],
#                    [2,4,8,8,2,0],
#                    [0,0,0,0,0,0]])

# print(matriz)
# print(mueve_izquierda(matriz))
# print(mueve_izquierda(mueve_izquierda(matriz)))



if __name__=="__main__":
    print("¡Este es el juego de 2048!")
    print("Vamos a generar nuestro tablero.")
    n=int(input("Introduce la longitud del lado del tablero: "))
    Tablero=tablero(n)
    Tablero=genera_numero(Tablero)

    print("\n",Tablero)
    while True:
        Tablero=genera_numero(Tablero)
        print("\n¿Hacia dónde quieres mover el tablero?")
        mueve=input("Introduce AR para moverlo hacia arriba, AB para moverlo hacia abajo,\nIZ para moverlo a la izquierda y DE pra moverlo a la derecha. \nSi quieres terminar el juego introduce EX.\n")
        if mueve=="AR":
            Tablero=mueve_arriba(Tablero)
            print("\n",Tablero)
        elif mueve=="AB":
            Tablero=mueve_abajo(Tablero)
            print("\n",Tablero)
        elif mueve=="IZ":
            Tablero=mueve_izquierda(Tablero)
            print("\n",Tablero)
        elif mueve=="DE":
            Tablero=mueve_derecha(Tablero)
            print("\n",Tablero)
        elif mueve=="EX":
            break
        else:
            print("No entendí")


