#Parte 1

def aplicar_no(lista,diccionario): # NOT kt -> ku
    diccionario[lista[3]] = (~diccionario[lista[1]]) & 0xFFFF
    return diccionario

def aplicar_or(lista,diccionario): # bo OR bu -> bv
    diccionario[lista[4]] = diccionario[lista[0]] | diccionario[lista[2]]
    return diccionario

def aplicar_or_primera(numero,lista,diccionario):
    diccionario[lista[4]] = numero | diccionario[lista[2]]
    return diccionario

def aplicar_or_segunda(lista,numero,diccionario):
    diccionario[lista[4]] = diccionario[lista[0]] | numero
    return diccionario

def aplicar_and_primera(numero,lista,diccionario): # bv AND bx -> by
    diccionario[lista[4]] = numero & diccionario[lista[2]]
    return diccionario

def aplicar_and_segunda(lista,numero,diccionario): # bv AND bx -> by
    diccionario[lista[4]] = diccionario[lista[0]] & numero
    return diccionario

def aplicar_and(lista,diccionario): # bv AND bx -> by
    diccionario[lista[4]] = diccionario[lista[0]] & diccionario[lista[2]]
    return diccionario

def aplicar_ls(lista,diccionario): # ip LSHIFT 15 -> it
    diccionario[lista[4]]=None
    diccionario[lista[4]] = diccionario[lista[0]]<<int(lista[2])
    return diccionario

def aplicar_rs(lista,diccionario): # iu RSHIFT 1 -> jn
    diccionario[lista[4]] = diccionario[lista[0]] >> int(lista[2])
    return diccionario
def aplicar_nada(lista,diccionario): #lx -> a
    diccionario[lista[3]]=diccionario[lista[0]]
    return diccionario

data=open("input_day7.txt").read().splitlines()
dato=[]
variables=[]
for i in range(len(data)):
    dato.append(data[i].rsplit(" "))
for i in range(len(dato)):
    variables.append(dato[i][len(dato[i])-1])

#seniales=dict.fromkeys(variables)
seniales={}

while len(variables)!=len(seniales):
    for i in range(len(dato)):
        if (len(dato[i]) == 3) and (dato[i][0][0] in "0123456789"):
            seniales[dato[i][len(dato[i]) - 1]]= int(dato[i][0])
        elif ("NOT" in dato[i]) and (dato[i][1] in seniales):
            seniales=aplicar_no(dato[i],seniales)
        elif ("AND" in dato[i]) and (dato[i][0] in seniales) and (dato[i][2] in seniales):
            seniales=aplicar_and(dato[i],seniales)
        elif ("AND" in dato[i]) and (dato[i][0][0] in "0123456789") and (dato[i][2] in seniales):
            seniales=aplicar_and_primera(int(dato[i][0]),dato[i],seniales)
        elif ("AND" in dato[i]) and (dato[i][0] in seniales) and (dato[i][2][0] in "0123456789"):
            seniales=aplicar_and_segunda(dato[i],int(dato[i][2]),seniales)
        elif ("OR" in dato[i]) and (dato[i][0] in seniales) and (dato[i][2] in seniales):
            seniales=aplicar_or(dato[i],seniales)
        elif ("OR" in dato[i]) and (dato[i][0][0] in "0123456789") and (dato[i][2] in seniales):
            seniales=aplicar_or_primera(int(dato[i][0]),dato[i],seniales)
        elif ("OR" in dato[i]) and (dato[i][0] in seniales) and (dato[i][2][0] in "0123456789"):
            seniales = aplicar_or_segunda(dato[i],int(dato[i][2]), seniales)
        elif ("LSHIFT" in dato[i]) and (dato[i][0] in seniales):
            seniales=aplicar_ls(dato[i],seniales)
        elif ("RSHIFT" in dato[i]) and (dato[i][0] in seniales):
            seniales=aplicar_rs(dato[i],seniales)
        elif len(dato[i]) == 3 and dato[i][0] in seniales:
            seniales[dato[i][2]] = int(seniales[dato[i][0]])

print(seniales['a'])

#Parte 2
seniales_2={}
while len(variables)!=len(seniales_2):
    for i in range(len(dato)):
        if (len(dato[i]) == 3) and (dato[i][0][0] in "0123456789"):
            seniales_2[dato[i][len(dato[i]) - 1]]= int(dato[i][0])
            seniales_2['b'] = seniales['a']
        elif ("NOT" in dato[i]) and (dato[i][1] in seniales_2):
            seniales_2=aplicar_no(dato[i],seniales_2)
        elif ("AND" in dato[i]) and (dato[i][0] in seniales_2) and (dato[i][2] in seniales_2):
            seniales_2=aplicar_and(dato[i],seniales_2)
        elif ("AND" in dato[i]) and (dato[i][0][0] in "0123456789") and (dato[i][2] in seniales_2):
            seniales_2=aplicar_and_primera(int(dato[i][0]),dato[i],seniales_2)
        elif ("AND" in dato[i]) and (dato[i][0] in seniales_2) and (dato[i][2][0] in "0123456789"):
            seniales_2=aplicar_and_segunda(dato[i],int(dato[i][2]),seniales_2)
        elif ("OR" in dato[i]) and (dato[i][0] in seniales_2) and (dato[i][2] in seniales_2):
            seniales_2=aplicar_or(dato[i],seniales_2)
        elif ("OR" in dato[i]) and (dato[i][0][0] in "0123456789") and (dato[i][2] in seniales):
            seniales_2=aplicar_or_primera(int(dato[i][0]),dato[i],seniales_2)
        elif ("OR" in dato[i]) and (dato[i][0] in seniales_2) and (dato[i][2][0] in "0123456789"):
            seniales_2 = aplicar_or_segunda(dato[i],int(dato[i][2]), seniales_2)
        elif ("LSHIFT" in dato[i]) and (dato[i][0] in seniales_2):
            seniales_2=aplicar_ls(dato[i],seniales_2)
        elif ("RSHIFT" in dato[i]) and (dato[i][0] in seniales_2):
            seniales_2=aplicar_rs(dato[i],seniales_2)
        elif len(dato[i]) == 3 and dato[i][0] in seniales_2:
            seniales_2[dato[i][2]] = int(seniales_2[dato[i][0]])

print(seniales_2['a'])




