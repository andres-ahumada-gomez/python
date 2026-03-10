#Parte 1
numero=36000000

def divisor(n):
    divisores = []
    for i in range(1, n + 1):
        if n % i == 0:
            divisores.append(i)
    return divisores

def casa(n):
    d=divisor(n)
    r=0
    for elf in d:
        r+=elf*10
    return r


i=831500
while casa(i)<numero:
    i+=1
print(i)

#Parte 2
'''
def casa2(n):
    d=divisor(n)
    m=min(len(d),50)
    r=0
    for elf in range(m):
        r+=d[elf]*11
    return r

j=831550
while casa2(j)<numero:
    j+=1
print(j)
'''
#Parte 2 - ChatGPT
def suma_elfos_parte2(n):
    s = 0
    i = 1
    while i*i <= n:
        if n % i == 0:
            d1 = i
            d2 = n // i

            # d1 es el elfo
            if n // d1 <= 50:
                s += d1

            # d2 es el otro elfo (evitar doble si cuadrado)
            if d2 != d1 and n // d2 <= 50:
                s += d2
        i += 1
    return s

def casa2(n):
    return 11 * suma_elfos_parte2(n)

j = 1
while casa2(j) < numero:
    j += 1
print(j)

