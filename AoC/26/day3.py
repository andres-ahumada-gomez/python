#Parte 1
lineas=open("input_day3.txt").read().splitlines()
lineas2=open("input_day3p.txt").read().splitlines()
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
    for i in range(l-t):
        for j in range(l-t):
            if rejilla[i][j]=="#" and rejilla[i+t][j]=="#" and rejilla[i][j+t]=="#" and rejilla[i+t][j+t]=="#":
                e+=1
    return e

c=0
for i in range(1,len(bosque)):
    c+=enc(bosque,i)
print(c)

#Parte 2
