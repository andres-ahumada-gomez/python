#Parte 1
import math

data=open("input_day8.txt").read().splitlines()

coordenadas=[]
for i in range(len(data)):
    coordenadas.append(data[i].split(","))
for i in range(len(data)):
    for j in range(3):
        coordenadas[i][j] = int(coordenadas[i][j])

id_coor={}
for i in range(1,len(coordenadas)+1):
    id_coor[str(i)]=coordenadas[i-1]
id_vertices=list(id_coor.keys())

def distancia(punto1, punto2):
    distancia = 0
    for i in range(len(punto1)):
        distancia += (punto1[i] - punto2[i])**2
    distancia = math.sqrt(distancia)
    return distancia

aristas_distancias=[]

for i in range(len(id_vertices)):
    for j in range(i + 1, len(id_vertices)):
        aristas_distancias.append((distancia(id_coor[id_vertices[i]],id_coor[id_vertices[j]]),id_vertices[i], id_vertices[j]))
aristas_distancias=sorted(aristas_distancias,key=lambda x: x[0])

def cicloos(v,llista):
    for i in range(len(llista)):
        if v in llista[i]:
            return i
    return -1
ciclos=[]
emparejamientos=1000
for (d,a,b) in aristas_distancias[:emparejamientos]:
    id_a = cicloos(a, ciclos)
    id_b = cicloos(b, ciclos)
    if id_a==-1 and id_b==-1:
        emparejamientos+=1
        ciclos.append([a,b])
    elif id_a>=0 and id_b==-1:
        emparejamientos+=1
        ciclos[id_a].append(b)
    elif id_a==-1 and id_b>=0:
        emparejamientos+=1
        ciclos[id_b].append(a)
    elif id_a>=0 and id_b>=0 and id_a != id_b:
        emparejamientos+=1
        ciclos[id_a]=ciclos[id_a]+ciclos[id_b]
        ciclos.pop(id_b)

todos_en_ciclos = set(v for ciclo in ciclos for v in ciclo)
for v in id_vertices:
    if v not in todos_en_ciclos:
        ciclos.append([v])


tamanos=sorted([len(c) for c in ciclos], reverse=True)
print(tamanos[0]*tamanos[1]*tamanos[2])

#Parte 2#
ciclos=[]
n_vertices = len(id_vertices)
i=0
for i, (d, a, b) in enumerate(aristas_distancias):
    id_a = cicloos(a, ciclos)
    id_b = cicloos(b, ciclos)

    if id_a == -1 and id_b == -1:
        ciclos.append([a, b])
    elif id_a >= 0 and id_b == -1:
        ciclos[id_a].append(b)
    elif id_a == -1 and id_b >= 0:
        ciclos[id_b].append(a)
    elif id_a >= 0 and id_b >= 0 and id_a != id_b:
        ciclos[id_a] = ciclos[id_a] + ciclos[id_b]
        ciclos.pop(id_b)
    if len(ciclos) == 1 and len(ciclos[0]) == n_vertices:
        x1=id_coor[a][0]
        x2=id_coor[b][0]
        break

print(x1*x2)