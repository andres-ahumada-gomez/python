import numpy as np

#Parte 1
with open('input_day18.txt', 'r', encoding='utf-8') as f:
    lights=[light.strip() for light in f if light.strip()!='']

luces = np.zeros((102, 102))

for i in range(len(lights)):
    for j in range(len(lights[i])):
        if lights[i][j]=='#':
            luces[i+1][j+1]=1
        else:
            luces[i+1][j+1]=0

def vecinos(r,c,luces):
    v=luces[r-1][c-1]+luces[r-1][c]+luces[r-1][c+1]+luces[r][c-1]+luces[r][c+1]+luces[r+1][c-1]+luces[r+1][c]+luces[r+1][c+1]
    return v

def actualizacion(luces):
    tab=luces.copy()
    for i in range(1,101):
        for j in range(1,101):
            if luces[i,j]==1:
                if vecinos(i,j,luces)==2 or vecinos(i,j,luces)==3:
                    tab[i,j]=1
                else:
                    tab[i,j]=0
            else:
                if vecinos(i,j,luces)==3:
                    tab[i,j]=1
                else:
                    tab[i,j]=0
    return tab

def encendidos(luces):
    c=0
    for i in range(len(luces)):
        for j in range(len(luces)):
            c+=luces[i,j]
    return c

luces2=luces.copy()
for i in range(100):
    luces2=actualizacion(luces2)
print(encendidos(luces2))
    
#Parte 2
def actualizacion2(luces):
    tab=luces.copy()
    for i in range(1,101):
        for j in range(1,101):
            if luces[i,j]==1:
                if vecinos(i,j,luces)==2 or vecinos(i,j,luces)==3:
                    tab[i,j]=1
                else:
                    tab[i,j]=0
            else:
                if vecinos(i,j,luces)==3:
                    tab[i,j]=1
                else:
                    tab[i,j]=0
    tab[1,1]=1
    tab[1,100]=1
    tab[100,1]=1
    tab[100,100]=1
    return tab

luces3=luces.copy()
luces3[1,1]=1
luces3[1,100]=1
luces3[100,1]=1
luces3[100,100]=1
for i in range(100):
    luces3=actualizacion2(luces3)
print(encendidos(luces3))


