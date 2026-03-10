#Parte 1
import itertools

data=open("input_day13.txt").read().splitlines()
datos=[]
for i in range(len(data)):
    datos.append(data[i].split(" "))
dat={}
personas=[]
for i in range(len(datos)):
    personas.append(datos[i][0])
    if datos[i][2]=="gain":
        dat[str((datos[i][0],datos[i][10]))]=int(datos[i][3])
    else:
        dat[str((datos[i][0], datos[i][10]))] = -int(datos[i][3])
personas=set(personas)
personas=sorted(personas)

def felicidad(combinacion):
    c=dat[str((combinacion[0],combinacion[1]+"."))]+dat[str((combinacion[1],combinacion[2]+"."))]+dat[str((combinacion[2],combinacion[3]+"."))]+dat[str((combinacion[3],combinacion[4]+"."))]+dat[str((combinacion[4],combinacion[5]+"."))]+dat[str((combinacion[5],combinacion[6]+"."))]+dat[str((combinacion[6],combinacion[7]+"."))]+dat[str((combinacion[7],combinacion[0]+"."))]
    c=c+dat[str((combinacion[7],combinacion[6]+"."))]+dat[str((combinacion[6],combinacion[5]+"."))]+dat[str((combinacion[5],combinacion[4]+"."))]+dat[str((combinacion[4],combinacion[3]+"."))]+dat[str((combinacion[3],combinacion[2]+"."))]+dat[str((combinacion[2],combinacion[1]+"."))]+dat[str((combinacion[1],combinacion[0]+"."))]+dat[str((combinacion[0],combinacion[7]+"."))]
    return c

permutaciones = list(itertools.permutations(personas))
perm=[]
for i in range(len(permutaciones)):
    perm.append(list(permutaciones[i]))

maxi=[]
for i in range(len(perm)):
    maxi.append(felicidad(perm[i]))
print(max(maxi))

#Parte 2
dat2=dat.copy()
for i in range(len(personas)):
    dat2[str(("Andrés",personas[i]+"."))] = 0
    dat2[str((personas[i],"Andrés."))] = 0

personas=personas+["Andrés"]

def felicidad2(combinacion):
    c=dat2[str((combinacion[0],combinacion[1]+"."))]+dat2[str((combinacion[1],combinacion[2]+"."))]+dat2[str((combinacion[2],combinacion[3]+"."))]+dat2[str((combinacion[3],combinacion[4]+"."))]+dat2[str((combinacion[4],combinacion[5]+"."))]+dat2[str((combinacion[5],combinacion[6]+"."))]+dat2[str((combinacion[6],combinacion[7]+"."))]+dat2[str((combinacion[7],combinacion[8]+"."))]+dat2[str((combinacion[8],combinacion[0]+"."))]
    c=c+dat2[str((combinacion[8],combinacion[7]+"."))]+dat2[str((combinacion[7],combinacion[6]+"."))]+dat2[str((combinacion[6],combinacion[5]+"."))]+dat2[str((combinacion[5],combinacion[4]+"."))]+dat2[str((combinacion[4],combinacion[3]+"."))]+dat2[str((combinacion[3],combinacion[2]+"."))]+dat2[str((combinacion[2],combinacion[1]+"."))]+dat2[str((combinacion[1],combinacion[0]+"."))]+dat2[str((combinacion[0],combinacion[8]+"."))]
    return c

permutaciones2 = list(itertools.permutations(personas))
perm2=[]
for i in range(len(permutaciones2)):
    perm2.append(list(permutaciones2[i]))

maxi2=[]
for i in range(len(perm2)):
    maxi2.append(felicidad2(perm2[i]))
print(max(maxi2))