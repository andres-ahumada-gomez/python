#Parte 1

data=open("input_day5.txt").read().splitlines()

rangos=[]
ingredientes=[]

for i in range(len(data)):
    if "-" in data[i]:
        rangos.append(data[i].split("-"))
    else:
        ingredientes.append(data[i])
ingredientes=ingredientes[1:]

def frescura(numero,lista):
    i1=int(lista[0])
    i2=int(lista[1])
    if i1<=numero and numero<=i2:
        return 1
    else:
        return 0

def fresco(numero,lista):
    c=0
    for i in range(len(lista)):
        c=c+frescura(numero,lista[i])
    if c>0:
        return 1
    else:
        return 0

cuenta=0
for i in range(len(ingredientes)):
    cuenta=cuenta+fresco(int(ingredientes[i]),rangos)
print(cuenta)

#Parte 2

# def compara_rangos(rango1,rango2):
#     i11=int(rango1[0])
#     i12=int(rango1[1])
#     i21=int(rango2[0])
#     i22=int(rango2[1])
#     ini=max(i11,i21)
#     fi=min(i12,i22)
#     if ini<=fi:
#         return [str(ini),str(fi)]
#     else:
#         return None
rangos_tuplas=[]
for i in range(len(rangos)):
    rangos_tuplas.append((int(rangos[i][0]),int(rangos[i][1])))

#ChatGPT
def reducir_rangos(rangos):
    if not rangos:
        return []

    # Ordenar por el inicio del rango
    rangos = sorted(rangos, key=lambda x: x[0])

    resultado = [rangos[0]]

    for inicio, fin in rangos[1:]:
        ultimo_inicio, ultimo_fin = resultado[-1]

        # Si hay solapamiento (intersección)
        if inicio <= ultimo_fin:
            # Unir rangos actualizando el fin
            resultado[-1] = (ultimo_inicio, max(ultimo_fin, fin))
        else:
            # No hay solapamiento
            resultado.append((inicio, fin))

    return resultado

rangos_sin_int=reducir_rangos(rangos_tuplas)
cuenta2=0
for i in range(len(rangos_sin_int)):
    cuenta2+=rangos_sin_int[i][1]-rangos_sin_int[i][0]+1

print(cuenta2)
