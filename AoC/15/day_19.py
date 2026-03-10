import re
#Parte 1
molecula='ORnPBPMgArCaCaCaSiThCaCaSiThCaCaPBSiRnFArRnFArCaCaSiThCaCaSiThCaCaCaCaCaCaSiRnFYFArSiRnMgArCaSiRnPTiTiBFYPBFArSiRnCaSiRnTiRnFArSiAlArPTiBPTiRnCaSiAlArCaPTiTiBPMgYFArPTiRnFArSiRnCaCaFArRnCaFArCaSiRnSiRnMgArFYCaSiRnMgArCaCaSiThPRnFArPBCaSiRnMgArCaCaSiThCaSiRnTiMgArFArSiThSiThCaCaSiRnMgArCaCaSiRnFArTiBPTiRnCaSiAlArCaPTiRnFArPBPBCaCaSiThCaPBSiThPRnFArSiThCaSiThCaSiThCaPTiBSiRnFYFArCaCaPRnFArPBCaCaPBSiRnTiRnFArCaPRnFArSiRnCaCaCaSiThCaRnCaFArYCaSiRnFArBCaCaCaSiThFArPBFArCaSiRnFArRnCaCaCaFArSiRnFArTiRnPMgArF'
moleculas=[]
with open('input_day19.txt', 'r', encoding='utf-8') as f:
    emplazos=[emplazo.strip() for emplazo in f if emplazo.strip()!='']
remplazos={}
for i in range(len(emplazos)):
    r=emplazos[i].split(' ')
    if r[0] not in remplazos:
        remplazos[r[0]]=[]
    remplazos[r[0]].append(r[2])

atomos=list(remplazos.keys())

def cambios(molecula,atomo,remplazos):
    nuevas=[]
    l=len(atomo)
    e=re.finditer(atomo,molecula)
    lugares=[m.start() for m in e]
    for lugar in lugares:
        for i in range(len(remplazos[atomo])):
            mol=molecula[:lugar]+remplazos[atomo][i]+molecula[lugar+l:]
            nuevas.append(mol)
    return nuevas

for atomo in atomos:
    moleculas+=cambios(molecula,atomo,remplazos)

print(len(set(moleculas)))

#Parte 2
moleculaS=[]
remplazoS={}
for i in range(len(emplazos)):
    r=emplazos[i].split(' ')
    remplazoS[r[2]]=r[0]
atomoS=list(remplazoS.keys())

def cambio(molecula,atomo,remplazos):
    l=len(atomo)
    e=re.finditer(atomo,molecula)
    lugares=[m.start() for m in e]
    mol=''
    for lugar in lugares:
        mol=molecula[:lugar]+remplazos[atomo]+molecula[lugar+l:]
    return mol
'''
for atomo in atomoS:
    molecula=cambio(molecula,atomo,remplazoS)
print(molecula)
'''

#Parte 2 ChatGPT

import re

def min_steps_formula(molecule: str) -> int:
    atoms = re.findall(r"[A-Z][a-z]?", molecule)
    return len(atoms) - atoms.count("Rn") - atoms.count("Ar") - 2*atoms.count("Y") - 1

print(min_steps_formula(molecula))




