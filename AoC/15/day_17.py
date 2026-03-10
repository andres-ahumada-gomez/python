from itertools import combinations

#Parte 1
with open('input_day17.txt', 'r', encoding='utf-8') as f:
    tanques=[int(tanque.strip()) for tanque in f if tanque.strip()!='']

def comb_buena(tanques,numero):
    resultados=[]
    for k in range(1, len(tanques) + 1):
        for comb in combinations(tanques, k):
            if sum(comb) == numero:
                resultados.append(comb)
    return resultados

combi=comb_buena(tanques,150)
print(len(combi))

#Parte 2
lens=[]
for i in range(len(combi)):
    lens.append(len(combi[i]))
m=min(lens)
c=0
for con in combi:
    if len(con)==m:
        c+=1
print(c)