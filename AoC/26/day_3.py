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
            if (rejilla[i][j],rejilla[i+t][j])==("#","#") and (rejilla[i][j+t],rejilla[i+t][j+t])==("#","#"):
                e+=1
    return e

c=0
for i in range(1,len(bosque)):
    c+=enc(bosque,i)
print(c)

#Parte 2

def convertir_en_numeros(rejilla):
    for i in range(len(rejilla)):
        for j in range(len(rejilla[0])):
            if rejilla[i][j] == ".":
                rejilla[i][j]=0
            else:
                rejilla[i][j]=1
    return rejilla

def agregar_marco(red):
    l1=len(red)
    red = [[0] * l1] + red + [[0] * l1]
    l=len(red)
    for i in range(l):
        red[i].append(0)
        red[i].insert(0,0)
    return red

b=convertir_en_numeros(bosque)
lb=len(b)

for i in range(lb):
    b=agregar_marco(b)

#for i in range(len(b)):
#    print(b[i])


def enc_2(rejilla,a,b):
    l=int(len(rejilla)/3)
    l2=int(2*len(rejilla)/3)
    e=0
    for i in range(l,l2):
        for j in range(l,l2):
            if (rejilla[i][j],rejilla[i+a][j+b])==(1,1) and (rejilla[i-b][j+a],rejilla[i+a-b][j+b+a])==(1,1):
                e+=1
    return e

d=0
for alpha in range(1,lb-1):
    for beta in range(1,lb-1):
        d+=enc_2(b,alpha,beta)

print(c+d)