#Resuelto con ChatGPT



input="hepxcrrq"
letras="abcdefghijklmnopqrstuvwxyz"
prohibidas=set("iol")

def sig_contrasena(palabra:str)->str:
    pal=list(palabra)
    i=len(pal)-1
    while i>=0:
        if pal[i]=='z':
            pal[i]=('a')
            i-=1
        else:
            pal[i]=chr(ord(pal[i])+1)
            break
    return "".join(pal)

def tiene_seguidas(palabra:str)->bool:
    for i in range(len(palabra)-2):
        a,b,c =palabra[i],palabra[i+1],palabra[i+2]
        if ord(b)==ord(a)+1 and ord(c)==ord(b)+1:
            return True
        return False

def tiene_dos(palabra:str)->bool:
    pares=set()
    i=0
    while i<len(palabra)-1:
        if palabra[i]==palabra[i+1]:
            pares.add(palabra[i])
            i+=2
        else:
            i+=1
    return len(pares)>=2

def tiene_prohibidas(palabra:str)->bool:
    return not any(c in prohibidas for c in palabra)

def es_valida(palabra:str)->bool:
    return tiene_dos(palabra) and tiene_seguidas(palabra) and tiene_prohibidas(palabra)

def siguiente_valida(palabra:str)->bool:
    palabra=sig_contrasena(palabra)
    while not es_valida(palabra):
        palabra=sig_contrasena(palabra)
    return palabra

print(siguiente_valida(input))