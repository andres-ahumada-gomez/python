#Parte 1

import re
data=open("input_day8.txt").read().splitlines()

def encuentra_asc(string):
    hexi = r'\\x[0-9A-Fa-f]{2}'
    coincidencias=re.findall(hexi,string)
    l=len(coincidencias)
    string=re.sub(hexi,'',string)
    return string, l
    #Voy a encontrar \x@@ en el string, quitarlos y devolver el string sin esos y un número que dice cuantos había
    #while con cond logi usando in
def encuentra_com(string):
    comilla=r'\\\"'
    coincidencias=re.findall(comilla,string)
    l=len(coincidencias)
    string=re.sub(comilla,'',string)
    #string=re.sub(comilla,'',string)
    return  string, l
def encuentra_dob(string):
    doble=r'\\\\'
    coincidencias=re.findall(doble,string)
    l=len(coincidencias)
    string=re.sub(doble,'',string)
    return string, l

def contar_string(string):
    l1 = len(string)  # longitud tal cual viene en el fichero

    s1, lasc = encuentra_asc(string)
    s2, lcom = encuentra_com(s1)
    s3, ldob = encuentra_dob(s2)

    # Ahora s3 es el string sin secuencias \x.., sin \" y sin \\.
    # Le quitamos las comillas exteriores:
    llet = len(s3) - 2

    l2 = lasc + lcom + ldob + llet
    return l1 - l2

c=0
for i in range(len(data)):
    c+=contar_string(data[i])
print(c)

e=0
for i in range(len(data)):
    e+=len(data[i])-len(eval(data[i]))
print(e)
#Parte 2

def codifica(string):
    codigo='"'
    for c in string:
        if c == '\\':
            codigo+='\\\\'
        elif c == '"':
            codigo+='\\"'
        else:
            codigo+=c
    codigo+='"'
    return codigo

f=0
for i in range(len(data)):
    f+=len(codifica(data[i]))-len(data[i])
print(f)