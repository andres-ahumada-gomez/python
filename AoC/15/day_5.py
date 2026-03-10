#Parte 1

def tres_vocales(string):
    i=0
    for j in range(len(string)):
        if "a"==string[j]:
            i+=1
        elif "e"==string[j]:
            i+=1
        elif "i"==string[j]:
            i+=1
        elif "o"==string[j]:
            i+=1
        elif "u"==string[j]:
            i+=1
    return i

def dos_letras(string):
    letras="abcdefghijklmnñopqrstuvwxyz"
    c=0
    for i in range(len(string)-1):
        for j in range(len(letras)):
            if string[i:i+2]==letras[j]+letras[j]:
                c+=1
    return c

def mal(string):
    cad=["ab","cd","pq","xy"]
    d=0
    for i in range(len(string)-1):
        if string[i:i+2] in cad:
            d+=1
    return d

def  nice(string):
    i=0
    if tres_vocales(string)>=3 and dos_letras(string)>0 and mal(string)==0:
        i=1
    return i

data=open("input_day5.txt").read().splitlines()
cue=0
for i in range(len(data)):
    cue=cue+nice(data[i])
print(cue)

#Parte 2
def dob_repe(string):
    i=0
    for j in range(len(string)-1):
        b=string[j:j+2]
        c=string[:j]
        d=string[j+2:]
        if b in c or b in d:
            i+=1
    return i

def dob_int(string):
    i=0
    for j in range(len(string)-2):
        if string[j]==string[j+2]:
            i+=1
    return i

def nice_2(string):
    i=0
    if dob_repe(string)>0 and dob_int(string)>0:
        i=1
    return i

cue_2=0
for i in range(len(data)):
    cue_2=cue_2+nice_2(data[i])
print(cue_2)

