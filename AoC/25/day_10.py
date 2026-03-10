from itertools import product
import itertools
import copy
import pulp 

#Parte 1
#Extraigo los datos del artivo .txt
data=open("input_day10.txt").read().splitlines()

#Separo cada línea con los espacios
maquinas=[]
for i in range(len(data)):
    maquinas.append(data[i].split(" "))

#Separo la parte del diagrama, los botones y su "sacudida"
for i in range(len(maquinas)):
    l=len(maquinas[i])
    maquinas[i]=[maquinas[i][0],maquinas[i][1:l-1],maquinas[i][l-1]]

#Traduzco el diagrama a ceros y unos (binario)
def traductor(diagrama):
    l=len(diagrama)
    diagrama=diagrama[1:l-1]
    numero=[]
    for j in diagrama:
        if j==".":
            numero.append(0)
        else:
            numero.append(1)
    return numero

for i in range(len(maquinas)):
    maquinas[i][0]=traductor(maquinas[i][0])

#Transformo los botones a números
def traductor2(botonera):
    l=len(botonera)
    for i in range(l):
        l2=len(botonera[i])
        botonera[i]=botonera[i][1:l2-1]
        botonera[i]=botonera[i].split(",")
        for j in range(len(botonera[i])):
            botonera[i][j]=int(botonera[i][j])
    return botonera

for i in range(len(maquinas)):
    maquinas[i][1]=traductor2(maquinas[i][1])


#Transformo en cada maquina los botones a binario
def traductor3(diagrama,botonera):
    l=len(diagrama)
    botonera2=[]
    for boton in botonera:
        b=[0]*l
        for i in range(len(boton)):
            b[boton[i]]=1
        botonera2.append(b)
    return botonera2

for i in range(len(maquinas)):
    maquinas[i][1]=traductor3(maquinas[i][0],maquinas[i][1])

maquinas2=copy.deepcopy(maquinas)

#Transformo a enteros
def traductor4(botoluc):
    l=len(botoluc)
    bl_inv=botoluc[::-1]
    rbotoluc=0
    for i in range(l):
        rbotoluc=rbotoluc+bl_inv[i]* (2**i)
    return rbotoluc


for i in range(len(maquinas)):
    maquinas[i][0]=traductor4(maquinas[i][0])
    for j in range(len(maquinas[i][1])):
        maquinas[i][1][j]=traductor4(maquinas[i][1][j])

#Genero todas las opciones de apretar los botones
def opc_bot(botonera):
    l=len(botonera)
    a,b=0,1
    opciones=[list(x) for x in itertools.product([a, b], repeat=l)]
    cliqueos={}
    for apreta in opciones:
        estado=0
        for j in range(len(apreta)):
            if apreta[j]==1:
                estado ^=botonera[j]
        cliqueos[tuple(apreta)]=estado
    return cliqueos
#Encuentro la mínima
def mino(diagrama,botonera):
    cliq=opc_bot(botonera)
    key = list(k for k, v in cliq.items() if v == diagrama)
    sumo=list(sum(i) for i in key)
    m=min(sumo)  
    return m

#Ahora encuentro el mínimo global
minus=0
for i in range(len(maquinas)):
    minus+=mino(maquinas[i][0],maquinas[i][1])
print(minus)

#Parte 2
#Transformar las sacudidas
def traductor5(sacudida):
    l=len(sacudida)
    sacudida=sacudida[1:l-1]
    sacudida2=list(sacudida.split(","))
    l2=len(sacudida2)
    for i in range(l2):
        sacudida2[i]=int(sacudida2[i])
    return sacudida2

for i in range(len(maquinas2)):
    maquinas2[i][2]=traductor5(maquinas2[i][2])

import pulp

def min_pulsaciones_pulp_binaria(A, objetivo, msg=False):
    """
    A: List[List[int]]  -> A[j][i] = 1 si el botón j incrementa el contador i
                           Dimensiones: m x n (m botones, n contadores)
    objetivo: List[int] -> b[i]
    """
    m = len(A)                 # botones
    n = len(objetivo)          # contadores

    # Validación básica
    if any(len(fila) != n for fila in A):
        raise ValueError("Dimensiones inconsistentes: cada fila de A debe tener longitud == len(objetivo).")

    prob = pulp.LpProblem("Joltage_Config", pulp.LpMinimize)

    x = [pulp.LpVariable(f"x_{j}", lowBound=0, cat=pulp.LpInteger) for j in range(m)]

    # Objetivo
    prob += pulp.lpSum(x)

    # Restricciones por contador i
    for i in range(n):
        prob += pulp.lpSum(A[j][i] * x[j] for j in range(m)) == objetivo[i], f"ctr_{i}"

    solver = pulp.PULP_CBC_CMD(msg=msg)
    status = prob.solve(solver)
    if pulp.LpStatus[status] != "Optimal":
        raise ValueError(f"No se encontró solución óptima. Estado: {pulp.LpStatus[status]}")

    x_sol = [int(pulp.value(v)) for v in x]
    total = int(pulp.value(prob.objective))
    return total, x_sol

con=0
for i in range(len(maquinas2)):
    con+=min_pulsaciones_pulp_binaria(maquinas2[i][1],maquinas2[i][2])[0]

print(con)


