#Parte 1
data=open("input_day6.txt").read().splitlines()
datos=[]
for i in range(len(data)):
    datos.append(data[i].split(" "))

for i in range(len(datos)):
    datos[i] = [x for x in datos[i] if x != '']

for i in range(4):
    for j in range(len(datos[i])):
        datos[i][j] = int(datos[i][j])

suma=0
multi=0
for i in range(1000):
    if datos[4][i]=="+":
        suma=suma+datos[0][i]+datos[1][i]+datos[2][i]+datos[3][i]
    else:
        multi=multi+datos[0][i]*datos[1][i]*datos[2][i]*datos[3][i]
print(suma+multi)

#Parte 2
data2=open("input_day6.txt").read().splitlines()

for i in range(len(data2[0])):
    if data2[0][i]==" " and data2[1][i]==" " and data2[2][i]==" " and data2[3][i]==" " and data2[4][i]==" ":
        data2[0]=data2[0][:i]+"x"+data2[0][i+1:]
        data2[1]=data2[1][:i]+"x"+data2[1][i+1:]
        data2[2]=data2[2][:i]+"x"+data2[2][i+1:]
        data2[3]=data2[3][:i]+"x"+data2[3][i+1:]
        data2[4]=data2[4][:i]+"x"+data2[4][i+1:]

datos2=[]
for i in range(len(data2)):
    datos2.append(data2[i].split("x"))
datos2[4]= [x for x in datos[4] if x != '']
def suma_cef(n1,n2,n3,n4):
    s=0
    for i in range(len(n1)):
        s=s+int(n1[i]+n2[i]+n3[i]+n4[i])
    return s

def mul_cef(n1,n2,n3,n4):
    m=1
    for i in range(len(n1)):
        m=m*int(n1[i]+n2[i]+n3[i]+n4[i])
    return m
suma2=0
multi2=0
for i in range(1000):
    if datos[4][i]=="+":
        suma2=suma2+suma_cef(datos2[0][i],datos2[1][i],datos2[2][i],datos2[3][i])
    else:
        multi2=multi2+mul_cef(datos2[0][i],datos2[1][i],datos2[2][i],datos2[3][i])
print(suma2+multi2)


