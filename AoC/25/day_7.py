#Parte 1
data=open("input_day7.txt").read().splitlines()
datos=[]
for i in range(len(data)):
    datos.append(list(data[i]))

def actualiza(tablero):
    dib=0
    for i in range(1,len(tablero)):
        for j in range(1,len(tablero[0])-1):
            if tablero[i-1][j]=="S":
                tablero[i][j]="|"
            elif tablero[i-1][j]=="|" and tablero[i][j]=="^":
                tablero[i][j-1]="|"
                tablero[i][j+1]="|"
                dib+=1
            elif tablero[i-1][j]=="|":
                tablero[i][j]="|"
    return tablero, dib

con=0
while con<len(datos):
    datos, dib = actualiza(datos)
    con+=1
print(con)
print(dib)

#Parte 2

data2=open("input_day7.txt").read().splitlines()

k=len(data2[0])
actual=[0]*k
actual[data2[0].index("S")]=1

for i in range(1,len(data2)):
    nuevo=[0]*k
    if all (c=="." for c in data2[i]):
        nuevo=actual.copy()
    else:
        for j in range(len(data2[i])):
            if data2[i][j]==".":
                nuevo[j]+=actual[j]
            elif data2[i][j]=="^":
                if j>0:
                    nuevo[j-1]+=actual[j]
                if j<k-1:
                    nuevo[j+1]+=actual[j]
    actual=nuevo

print(sum(actual))






