#Parte 1
#Extraigo los datos del artivo .txt
data=open("input_day11.txt").read().splitlines()
#Separo aparatos y salidas
apsa=[]
for i in range(len(data)):
    apsa.append(data[i].split(":"))
#Obtengo los aparatos y salidas en diccionario
aparatos={}
for i in range(len(apsa)):
    aparatos[apsa[i][0]]=apsa[i][1].split(' ')[1:]

#Creo las trayectorias
trayectorias=[]

'''
#Creo trayectorias a una salida particular
def pasos(aparatos,trayectorias):
    trayectorias2=[]
    for i in range(len(trayectorias)):
        pasitos=[k for k, v in aparatos.items() if trayectorias[i][0] in v]
        for j in range(len(pasitos)):
            trayectorias2.append([pasitos[j]]+trayectorias[i])
    return trayectorias2

#Actualizo trayectorias hasta que encuentro el primer "out" y encuentro la trayectoria más corta
encontrado=False
while True:
    trayectorias=pasos(aparatos,trayectorias)
    for i in range(len(trayectorias)):
        if trayectorias[i][0]=='you':
            print(len(trayectorias[i]))
            print(trayectorias[i])
            encontrado=True
            break

    if encontrado:
        break
'''
def paso(aparato,trayectorias):
    for i in range(len(aparatos[aparato])):
        trayectorias.append([aparato,aparatos[aparato][i]])
    return trayectorias
'''
def sig_paso(aparatos,trayectorias):
    tray=[]
    trayectorias3=trayectorias.copy()
    for i in range(len(trayectorias)):
        if trayectorias[i][-1]=='out':
            tray.append(trayectorias[i][-1])
        else:
            trayectorias2=[]
            for j in range(len(aparatos[trayectorias[i][-1]])):
                trayectorias2.append(trayectorias[i].append(aparatos[trayectorias[i][-1]][j]))
            trayectorias3=trayectorias[:i]+trayectorias2+trayectorias[i+1:]
    return tray
'''

def caminos_simples(G, origen, destino):
    res = []
    camino = [origen]
    visitados = {origen}

    def dfs(u):
        if u == destino:
            res.append(camino.copy())
            return
        for v in G.get(u, []):
            if v in visitados:
                continue
            visitados.add(v)
            camino.append(v)
            dfs(v)
            camino.pop()
            visitados.remove(v)

    dfs(origen)
    return res

print(len(caminos_simples(aparatos,'you','out')))


#Parte 2
'''
tray=caminos_simples(aparatos,'svr','out')
c=0

for i in range(len(tray)):
    a=set(tray[i])
    if ('fft' in a) and ('dac' in a):
        c+=1
print(c)
'''
# Solución ChatGPT para parte 2

from functools import lru_cache

def parse_graph(text: str):
    g = {}
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        left, right = line.split(":")
        node = left.strip()
        outs = right.strip().split() if right.strip() else []
        g[node] = outs
    return g

def count_paths_with_constraints(graph, start="svr", end="out", must=("dac", "fft")):
    must_set = set(must)
    must_index = {name: i for i, name in enumerate(must)}  # dac->0, fft->1

    def add_mask(node, mask):
        if node in must_set:
            mask |= 1 << must_index[node]
        return mask

    start_mask = add_mask(start, 0)

    @lru_cache(None)
    def dp(node, mask):
        # Si llego a 'out', cuento 1 solo si ya vi ambos
        if node == end:
            return 1 if mask == (1 << len(must)) - 1 else 0

        total = 0
        for nxt in graph.get(node, []):
            total += dp(nxt, add_mask(nxt, mask))
        return total

    return dp(start, start_mask)

if __name__ == "__main__":
    example = """\
svr: aaa bbb
aaa: fft
fft: ccc
bbb: tty
tty: ccc
ccc: ddd eee
ddd: hub
hub: fff
eee: dac
dac: fff
fff: ggg hhh
ggg: out
hhh: out
"""
    g = parse_graph(example)
    ans = count_paths_with_constraints(g, start="svr", end="out", must=("dac", "fft"))
    print(ans)  # debería imprimir 2 en el ejemplo

with open("input_day11.txt", "r", encoding="utf-8") as f:
    text = f.read()

g = parse_graph(text)
ans = count_paths_with_constraints(g, start="svr", end="out", must=("dac", "fft"))
print(ans)

