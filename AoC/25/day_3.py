#Parte 1
data=open("input_day3.txt").read().splitlines()
datos=[]
for i in range(len(data)):
    datos.append([int(d) for d in data[i]])

def max2(renglon):
    l=len(renglon)
    i1, m1 = max(enumerate(renglon[:l-1]), key=lambda x:x[1])
    m2 = max(renglon[i1+1:])
    s=str(m1)+str(m2)
    return s

suma=0
for i in range(len(datos)):
    suma+=int(max2(datos[i]))
print(suma)

#Parte 2
def max12(renglon):
    nums=[]
    c=0
    s=""
    while(c<12):
        l = len(renglon)
        renglon_bis=renglon[:l-11+c]
        i, m = max(enumerate(renglon_bis), key=lambda x: x[1])
        nums.append(m)
        renglon=renglon[i+1:]
        c+=1
    for num in nums:
        s+=str(num)
    return s

suma2=0
for i in range(len(datos)):
    suma2+=int(max12(datos[i]))
print(suma2)

