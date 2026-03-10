input=1113122113
numero=str(input)
def rachas(num):
    rachas=[]
    digito_actual=num[0]
    contador=1
    for i in range(1,len(num)):
        if num[i]==digito_actual:
            contador+=1
        else:
            rachas.append((digito_actual,str(contador)))
            digito_actual=num[i]
            contador=1
    rachas.append((digito_actual, str(contador)))
    nuevo_num=""
    for i in range(len(rachas)):
        nuevo_num=nuevo_num+rachas[i][1]+rachas[i][0]
    return nuevo_num

j=1
while j<=50:
    numero=rachas(numero)
    j+=1

print(len(numero))