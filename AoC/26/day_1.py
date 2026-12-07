#Parte 1
data=open("input_day1.txt").read().splitlines()

inventario={}
for i in data:
    if i in inventario:
        inventario[i]+=1
    else:
        inventario[i]=1
claves=sorted(inventario,key=inventario.get,reverse=True)[:3]
m=1
for i in range(len(claves)):
    m*=int(claves[i]) 
print(m)

#Parte 2
claves2=sorted(inventario,key=inventario.get)[:3]
m2=1
for i in range(len(claves2)):
    m2*=int(claves2[i]) 
print(m2)

