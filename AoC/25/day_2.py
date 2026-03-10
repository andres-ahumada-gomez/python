#Parte 1
input="4487-9581,755745207-755766099,954895848-955063124,4358832-4497315,15-47,1-12,9198808-9258771,657981-762275,6256098346-6256303872,142-282,13092529-13179528,96201296-96341879,19767340-19916378,2809036-2830862,335850-499986,172437-315144,764434-793133,910543-1082670,2142179-2279203,6649545-6713098,6464587849-6464677024,858399-904491,1328-4021,72798-159206,89777719-90005812,91891792-91938279,314-963,48-130,527903-594370,24240-60212"

input_l=input.split(",")
input_ll=[]
for i in range(len(input_l)):
    input_ll.append(input_l[i].split("-"))
for i in range(len(input_ll)):
    input_ll[i][0]=int(input_ll[i][0])
    input_ll[i][1]=int(input_ll[i][1])

def es_invalido(numero):
    num=str(numero)
    l=int(len(num)/2)
    if len(num)%2==1:
        return 0, 0
    else:
        if num[:l]==num[l:]:
            return 1, numero
        else:
            return 0, 0

def cuantos_rango(numero1, numero2):
    c=0
    sum=0
    for i in range(numero1, numero2+1):
        c+=es_invalido(i)[0]
        sum+=es_invalido(i)[1]
    return c, sum

cuenta=0
for i in range(len(input_ll)):
    cuenta+=cuantos_rango(input_ll[i][0], input_ll[i][1])[1]

print(cuenta)

#Parte 2


def divisores(n):
    return [i for i in range(1, n + 1) if n % i == 0]

def es_invalido2(numero):
    num=str(numero)
    d=divisores(len(num))
    p_d=[]
    for divisor in d:
        subnum = [num[i:i + divisor] for i in range(0, len(num), divisor)]
        p_d.append(len(set(subnum)))
    if 1 in p_d[:-1]:
        return 1, numero
    else:
        return 0, 0

def cuantos_rango2(numero1, numero2):
    c = 0
    sum = 0
    for i in range(numero1, numero2 + 1):
        c += es_invalido2(i)[0]
        sum += es_invalido2(i)[1]
    return c, sum

cuenta2=0
for i in range(len(input_ll)):
    cuenta2+=cuantos_rango2(input_ll[i][0], input_ll[i][1])[1]

print(cuenta2)

