
with open('input_day12.txt', 'r', encoding='utf-8') as f:
    lineas=[linea.strip() for linea in f if linea.strip()!='']

patrones={}
i=0
while i<len(lineas):
    key=int(lineas[i].replace(':',''))
    bloque=lineas[i+1:i+4]
    patrones[key]=bloque
    i+=4
tamaños=[7,6,7,5,7,7]

regiones=open('input_day122.txt').read().splitlines()

for i in range(len(regiones)):
    regiones[i]=regiones[i].split(':')
    regiones[i][0]=regiones[i][0].split('x')
    regiones[i][1]=regiones[i][1].lstrip()
    for j in range(2):
        regiones[i][0][j]=int(regiones[i][0][j])
    regiones[i][1]=regiones[i][1].split(' ')
    for j in range(6):
        regiones[i][1][j]=int(regiones[i][1][j])


def imposible_caben(region,tamaños):
    zona=region[0][0]*region[0][1]
    regalos=0
    for i in range(len(region[1])):
        regalos+=tamaños[i]*region[1][i]
    if regalos>zona:
        return 1
    else:
        return 0
    
c=0
for i in range(len(regiones)):
    c+=imposible_caben(regiones[i],tamaños)
print(c)

def caben_simple(region):
    alto=region[0][0]//3
    ancho=region[0][1]//3
    zonas=alto*ancho
    regalos=0
    for i in range(len(region[1])):
        regalos+=region[1][i]
    if zonas>=regalos:
        return 1
    else:
        return 0

d=0 
for i in range(len(regiones)):
    if imposible_caben(regiones[i],tamaños)==0:
        d+=caben_simple(regiones[i])
print(d)
print(c+d)