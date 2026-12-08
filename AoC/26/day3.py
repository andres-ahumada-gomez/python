#Parte 1
lineas=open("input_day3.txt").read().splitlines()
bosque=[]
for linea in lineas:
    bosque.append([c for c in linea])
print(len(bosque[0]))
print(len(bosque))