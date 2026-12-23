#Parte 1
codigos=open("input_day4.txt").read().splitlines()

def patrones(codigo):
    l=len(codigo)
    for i in range(1,l+1):
        for j in range(i):
            col=set(codigo[j::i])
            col.discard("?")
            if not (len(col)==1 or len(col)==0):
                break
        else:
            return i

c=0
for a in codigos:
    c+=patrones(a)
print(c)

#Parte 2
d=''
for codigo in codigos:
    d+=codigo
print(patrones(d))