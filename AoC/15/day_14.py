#Parte 1
with open('input_day14.txt', 'r', encoding='utf-8') as f:
    lineas=[linea.strip() for linea in f if linea.strip()!='']
datos={}
nombres=[]
for i in range(len(lineas)):
    lineas[i]=lineas[i].split(' ')
    datos[lineas[i][0]]=[int(lineas[i][3]),int(lineas[i][6]),int(lineas[i][13]),int(lineas[i][6])+int(lineas[i][13])]
    nombres.append(lineas[i][0])

def dist(datos,reno,tiempo):
    v=datos[reno][0]
    a=datos[reno][1]
    c=datos[reno][3]
    if tiempo%c<=a:
        dis=(tiempo//c)*v*a+(tiempo%c)*v
    else:    
        dis=(tiempo//c)*v*a+a*v
    return dis

tiempo=2503
carrera=[]
for venado in nombres:
    carrera.append([venado,dist(datos,venado,tiempo)])
m=max(carrera,key=lambda x:x[1])
print(m)

#Parte 2
puntaje={}
for venado in nombres:
    puntaje[venado]=0

def ganador(t):
    carrera=[]
    for venado in nombres:
        carrera.append([venado,dist(datos,venado,t)])
    m=max(carrera,key=lambda x:x[1])
    maximos = [x for x in carrera if x[1] == m[1]]
    return maximos

t=1
while t<=tiempo:
    for i in range(len(ganador(t))):
        puntaje[ganador(t)[i][0]]+=1
    t+=1
#print(puntaje)
m2=max(puntaje, key=puntaje.get)
print(m2)
print(puntaje[m2])