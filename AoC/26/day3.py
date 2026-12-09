#Parte 1
lineas=open("input_day3.txt").read().splitlines()
lineas2=open("input_day3_prueba.txt").read().splitlines()
bosque=[]
bosque_prueba=[]
for linea in lineas:
    bosque.append([c for c in linea])
for linea in lineas2:
    bosque_prueba.append([c for c in linea])

def enc(rejilla,tamaño):
    l=len(rejilla)
    t=tamaño
    e=0
    for i in range(l-t+1):
        if rejilla[i][i]=="#" and rejilla[i+t][i]=="#" and rejilla[i][i+t]=="#" and rejilla[i+t][i+t]=="#":
            e+=1
    return e


print(bosque_prueba)
