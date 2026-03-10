#Parte 2
import hashlib
input="yzbqklnj"

#Parte 1
i=0
while i>=0:
    n=input+str(i)
    nm=hashlib.md5(n.encode()).hexdigest()
    if nm[0:5]=="00000":
        print(i)
        break
    elif nm[0:5]!="00000":
        i+=1
print(nm)

i=0
while i>=0:
    n=input+str(i)
    nm=hashlib.md5(n.encode()).hexdigest()
    if nm[0:6]=="000000":
        print(i)
        break
    elif nm[0:6]!="000000":
        i+=1
print(nm)