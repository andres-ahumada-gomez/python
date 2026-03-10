data=open("input_day2.txt").read().splitlines()
dato=[]
area=0
liston=0
for i in range(len(data)):
    dato.append(data[i].split("x"))
for i in range(len(dato)):
    l=int(dato[i][0])
    w=int(dato[i][1])
    h=int(dato[i][2])
    m=min(l*w,w*h,h*l)
    a=2*l*w+2*l*h+2*w*h+m
    area+=a
    li=[l,w,h]
    l1=min(li)
    li.remove(l1)
    l2=min(li)
    liston=liston+2*l1+2*l2+l*w*h
print(area)
print(liston)