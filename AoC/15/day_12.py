#Parte 1
import json

with open("input_day12.json", "r", encoding="utf-8") as archivo:
    datos = json.load(archivo)

def saca_numeros(dic):
    numeros=[]
    if isinstance(dic,(int,float)):
        numeros.append(dic)
    elif isinstance(dic,dict):
        for v in dic.values():
            numeros.extend(saca_numeros(v))
    elif isinstance(dic,list):
        for v in dic:
            numeros.extend(saca_numeros(v))
    return numeros

s=0
for i in saca_numeros(datos):
    s=s+i
print(s)

#Parte 2

def saca_numeros2(dic):
    numeros=[]
    if isinstance(dic,(int,float)):
        numeros.append(dic)
    elif isinstance(dic,dict):
        if "red" not in dic.values():
            for v in dic.values():
                numeros.extend(saca_numeros2(v))
    elif isinstance(dic,list):
        for v in dic:
            numeros.extend(saca_numeros2(v))
    return numeros

s2=0
for i in saca_numeros2(datos):
    s2=s2+i
print(s2)
print(type(datos.values()))