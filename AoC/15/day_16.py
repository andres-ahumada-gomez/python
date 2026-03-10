with open('input_day16.txt', 'r', encoding='utf-8') as f:
    sues=[sue.strip() for sue in f if sue.strip()!='']
tias={}

for i in range(len(sues)):
    sues2=sues.copy()
    s=sues[i].find(':')
    e=sues[i].find(' ',s)
    d={}
    l=sues[i][e+1:].split(',')
    for j in range(3):
        l[j]=l[j].split(':')
        d[l[j][0].strip()]=int(l[j][1].strip())
    tias[sues2[i][4:s]]=d

tia_sue={'children': 3, 'cats': 7, 'samoyeds': 2, 'pomeranians': 3, 'akitas': 0, 'vizslas': 0, 'goldfish': 5, 'trees': 3,'cars': 2, 'perfumes': 1}

def tiaa(tia_sue,tia):
    componentes=list(tia.keys())
    if tia[componentes[0]]==tia_sue[componentes[0]] and tia[componentes[1]]==tia_sue[componentes[1]] and tia[componentes[2]]==tia_sue[componentes[2]]:
        return tia
    return None

for tia in tias:
    if not tiaa(tia_sue,tias[tia])==None:
        TIA=tiaa(tia_sue,tias[tia])

key = next(k for k, v in tias.items() if v == TIA)
print(key)

#Parte 2
def tiaaa(tia):
    if tia.get('children',3)==3 and tia.get('cats',2)<3 and tia.get('samoyeds',3)==3 and tia.get('pomeranians',4)>3 and tia.get('akitas',3)==3 and tia.get('vizslas',3)==3 and tia.get('goldfish',4)>3 and tia.get('trees',2)<3 and tia.get('cars',3)==3 and tia.get('perfumes',3)==3:
        return tia
    return None

for tia in tias:
    if not tiaaa(tias[tia])==None:
        TIA2=tiaaa(tias[tia])

key2 = next(k for k, v in tias.items() if v == TIA2)
print(key2)

#Parte 2 ChatGPT

TARGET = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}

def match_part2(sue):
    for k, v in sue.items():  # SOLO lo que sabemos de esa Sue
        t = TARGET[k]
        if k in ("cats", "trees"):
            if not (v > t):
                return False
        elif k in ("pomeranians", "goldfish"):
            if not (v < t):
                return False
        else:
            if v != t:
                return False
    return True

# Encontrar la Sue correcta
for sue_id, sue_data in tias.items():
    if match_part2(sue_data):
        print(sue_id)
        break
