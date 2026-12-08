#Parte 1
programa="rvgovgoggygrgovoogogoygoryryorgyyrrgoygggrvrrvroggrgyrgvoggrygroggrygovrogorggvvoorrggoggrvgoogrggrvyororroovrgvrgroggoyogggvorggyvrovyrrgrorvygggrgvrrgrgroggvvoggyvvrygrogygyyooyvgggogoggygrorooyogrvrggvrrggorogryorrrggogrrrrvyvrrorrrogoygvggvogorgrrvogygroyrygrvooggrrovvoryvorggvyyyrorrgyoorrorrgvrvoggroorovggrgvgrvrgorryogoygvvgoyrrorgrvgyvogorygyrgoorovorgrrrrroyggrvrggyggorgrorgrogvgrrgyrvvygrgyorororggrvyvyooorgggrrygryvoogygggrrryvoyorvvyrgrvogrgggggggovorgvrroyvgvorrrryggogryyoogvyogyrvrrrooogrvorgyogroyoroogroyvgvygovooggrrrrrovrrorggvrggggggyvyvgggoororoorryrgyrgrrvrygogoyggorgyrvgorrrgorgrggoogyyyvgyoroyyyroyogrrvrrggryryyoygogyygrrvrvgrororogvrgggyyvvoovyoryrgooyvyrooyvvogyvrgrrorovygovyoyovygygoygyvgyrvgryorvgrgyvyoogrryyrvrvgrrvrgogorrooooggroryyrgrvyogorrgyyyroyoooorvrooryvogororovyrgyovyggoorrrvgroororgvrvygrgoryrggyoggoggyroogvygooyoggorgovvvoorogvvrogrygrrvgyggorogryrogrovrgrgogygrvyggvyogrgrgogggygoorggovg"

l=len(programa)
ruta_r="roygbvr"
ruta_o="oygbvro"
ruta_y="ygbvroy"
ruta_g="gbvroyg"
ruta_b="bvroygb"
ruta_v="vroygbv"
posicion=ruta_r.index(programa[0],1)
for i in range(1,l):
    if programa[i-1]=="r":
        posicion+=ruta_r.index(programa[i],1)
    elif programa[i-1]=="o":
        posicion+=ruta_o.index(programa[i],1)
    elif programa[i-1]=="y":
        posicion+=ruta_y.index(programa[i],1)
    elif programa[i-1]=="g":
        posicion+=ruta_g.index(programa[i],1)
    elif programa[i-1]=="b":
        posicion+=ruta_b.index(programa[i],1)
    elif programa[i-1]=="v":
        posicion+=ruta_v.index(programa[i],1)
print(posicion)

#Parte 2
#roygbv
def d(x,y):
    if x=="r":
        return ruta_r.index(y,1)
    elif x=="o":
        return ruta_o.index(y,1)
    elif x=="y":
        return ruta_y.index(y,1)
    elif x=="g":
        return ruta_g.index(y,1)
    elif x=="b":
        return ruta_b.index(y,1)
    elif x=="v":
        return ruta_v.index(y,1)

programa2=programa
dis=[d("r",z) for z in programa2]
programa_n=programa2[dis.index(max(dis))]
programa2=programa2.replace(programa2[dis.index(max(dis))],"",1)
l2=len(programa2)
for i in range(l2):
    dis2=[d(programa_n[-1],w) for w in programa2]
    programa_n+=programa2[dis2.index(max(dis2))]
    programa2=programa2.replace(programa2[dis2.index(max(dis2))],"",1)

l3=len(programa_n)
posicion2=ruta_r.index(programa_n[0],1)
for i in range(1,l3):
    if programa_n[i-1]=="r":
        posicion2+=ruta_r.index(programa_n[i],1)
    elif programa_n[i-1]=="o":
        posicion2+=ruta_o.index(programa_n[i],1)
    elif programa_n[i-1]=="y":
        posicion2+=ruta_y.index(programa_n[i],1)
    elif programa_n[i-1]=="g":
        posicion2+=ruta_g.index(programa_n[i],1)
    elif programa_n[i-1]=="b":
        posicion2+=ruta_b.index(programa_n[i],1)
    elif programa_n[i-1]=="v":
        posicion2+=ruta_v.index(programa_n[i],1)
print(posicion2)


