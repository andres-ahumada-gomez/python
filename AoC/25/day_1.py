#Parte 1
data=open("input_day1.txt").read().splitlines()
p=0
dial=50
for i in range(len(data)):
    if data[i][0]=="L":
        dial=dial - int(data[i][1:])
    elif data[i][0]=="R":
        dial=dial + int(data[i][1:])

    if dial<0 or dial>99:
        dial=dial%100

    if dial==0:
        p=p+1
print(dial)
print(p)

#Parte 2
pas=0
dial=50
for instruccion in data:
    direccion=instruccion[0]
    movimiento=int(instruccion[1:])
    posicion=dial
    if direccion=="L":
        dial = (dial - movimiento)%100
        if movimiento>posicion:
            pas+=1+(movimiento-posicion-1)//100
    else:
        dial = (dial + movimiento)%100
        if movimiento+posicion>=100:
            pas+=1+(posicion+movimiento-100)//100

print(pas)

#Versión Chata
data = open("input_day1.txt").read().splitlines()

dial = 50
veces_cero = 0

for instruccion in data:
    direccion = instruccion[0]
    movimiento = int(instruccion[1:])

    if direccion == "R":
        # veces que cruzas 0 y/o terminas en 0 al ir hacia la derecha
        veces_cero += (dial + movimiento) // 100
        dial = (dial + movimiento) % 100

    else:  # "L"
        if dial == 0:
            # estando en 0 y yendo hacia la izquierda, pasas por 0 cada 100 pasos
            veces_cero += movimiento // 100
        elif movimiento < dial:
            # no llegas a 0, solo bajas pero no lo alcanzas
            pass
        else:
            # llegas a 0 al menos una vez
            veces_cero += 1 + (movimiento - dial) // 100
        dial = (dial - movimiento) % 100

print(veces_cero)
