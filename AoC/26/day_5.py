#Parte 1
from itertools import product
botones=set(['[bksp]','[2]','[9]','[0->4]','[*9]','[/2]','[oct]','[*6]','[1->9]'])

def teclado(boton:str,numero:int):
    n_letra=str(numero)
    if boton=='[9]':
        if n_letra=='0':
            n_letra='9'
        else:
            n_letra=n_letra+'9'
    elif boton=='[1->9]':
        n_letra=n_letra.replace('1','9')
    elif boton=='[*9]':
        n_letra=numero*9
    elif boton=='[/2]':
        n_letra=numero//2
    elif boton=='[oct]':
        if n_letra=='0':
            n_letra='0'
        else:
            n_letra=str(oct(numero)).lstrip('0o')
    elif boton=='[bksp]':
        if len(n_letra)==1:
            n_letra=0
        else:
            n_letra=n_letra[:-1]
    elif boton=='[2]':
        if n_letra=='0':
            n_letra='2'
        else:
            n_letra=n_letra+'2'
    elif boton=='[0->4]':
        n_letra=n_letra.replace('0','4')
    elif boton=='[*6]':
        n_letra=numero*6
    if len(str(n_letra))>4:
        n_letra=numero
    return int(n_letra)

apr=list(botones)
apr2=list(product(botones,repeat=2))
apr3=list(product(botones,repeat=3))

resultados=[]
for opc in apr:
    resultados.append(teclado(opc,0))

for opc in apr2:
    resultados.append(teclado(opc[1],teclado(opc[0],0)))

for opc in apr3:
    resultados.append(teclado(opc[2],teclado(opc[1],teclado(opc[0],0))))

resultados_set=set(resultados)
resultados_list=list(resultados_set)
c=0
for i in resultados_list:
    c+=i
print(c)

#Parte 2
def aplicaciones(resultados):
    botones=['[bksp]','[2]','[9]','[0->4]','[*9]','[/2]','[oct]','[*6]','[1->9]']
    resultados2=[]
    for i in range(len(resultados)):
        for j in range(len(botones)):
            resultados2.append(teclado(botones[j],resultados[i]))
    resultados3=set(resultados2)
    return list(resultados3)

resultadoss=[0]
while True:
    l=len(resultadoss)
    resultadoss=aplicaciones(resultadoss)
    l2=len(resultadoss)
    if(l==l2):
        break

resultadoss_set=set(resultadoss)
resultadoss_list=list(resultadoss_set)
d=0
for i in resultadoss_list:
    d+=i
print(d)