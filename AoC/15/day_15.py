#Parte 1
with open('input_day15.txt', 'r', encoding='utf-8') as f:
    ingres=[ingre.strip() for ingre in f if ingre.strip()!='']
ingredientes={}
for i in range(len(ingres)):
    ingres[i]=ingres[i].split(':')
    ingredientes[ingres[i][0]]=ingres[i][1:]
for ingrediente in ingredientes:
    ingredientes[ingrediente]=ingredientes[ingrediente][0].split(',')
    for j in range(len(ingredientes[ingrediente])):
        ingredientes[ingrediente][j]=int(ingredientes[ingrediente][j][ingredientes[ingrediente][j].rfind(' ')+1:])

def capacidad(sugar,sprinkles,candy,chocolate,ingredientes):
    c=ingredientes['Sugar'][0]*sugar+ingredientes['Sprinkles'][0]*sprinkles+ingredientes['Candy'][0]*candy+ingredientes['Chocolate'][0]*chocolate
    return c
def durabilidad(sugar,sprinkles,candy,chocolate,ingredientes):
    d=ingredientes['Sugar'][1]*sugar+ingredientes['Sprinkles'][1]*sprinkles+ingredientes['Candy'][1]*candy+ingredientes['Chocolate'][1]*chocolate
    return d
def sabor(sugar,sprinkles,candy,chocolate,ingredientes):
    s=ingredientes['Sugar'][2]*sugar+ingredientes['Sprinkles'][2]*sprinkles+ingredientes['Candy'][2]*candy+ingredientes['Chocolate'][2]*chocolate
    return s
def textura(sugar,sprinkles,candy,chocolate,ingredientes):
    t=ingredientes['Sugar'][3]*sugar+ingredientes['Sprinkles'][3]*sprinkles+ingredientes['Candy'][3]*candy+ingredientes['Chocolate'][3]*chocolate
    return t

def cuatruplas():
    start = 0 
    numeros=[]
    for a in range(start, 101):
        max_b = 100 - a
        for b in range(start, max_b + 1):
            max_c = 100 - a - b
            for c in range(start, max_c + 1):
                d = 100 - a - b - c
                if d >= start:
                    numeros.append([a,b,c,d])
    return numeros
tuplas=cuatruplas()
puntajes=[]
puntajes2=[]
n=0
for i in range(len(tuplas)):
    max_c=max(0,capacidad(tuplas[i][0],tuplas[i][1],tuplas[i][2],tuplas[i][3],ingredientes))
    max_d=max(0,durabilidad(tuplas[i][0],tuplas[i][1],tuplas[i][2],tuplas[i][3],ingredientes))
    max_s=max(0,sabor(tuplas[i][0],tuplas[i][1],tuplas[i][2],tuplas[i][3],ingredientes))
    max_t=max(0,textura(tuplas[i][0],tuplas[i][1],tuplas[i][2],tuplas[i][3],ingredientes))
    calorias=ingredientes['Sugar'][4]*tuplas[i][0]+ingredientes['Sprinkles'][4]*tuplas[i][1]+ingredientes['Candy'][4]*tuplas[i][2]+ingredientes['Chocolate'][4]*tuplas[i][3]
    if calorias==500:
        puntajes2.append(max_c*max_d*max_s*max_t)
    puntajes.append(max_c*max_d*max_s*max_t)
    
m=max(puntajes)
i=puntajes.index(m)
print(m,i)

#Parte 2
m2=max(puntajes2)
print(m2)