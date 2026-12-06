#Parte 1
data=open("input_day1.txt").read().splitlines()

input_l=input.split(",")
input_ll=[]
for i in range(len(input_l)):
    input_ll.append(input_l[i].split("-"))
for i in range(len(input_ll)):
    input_ll[i][0]=int(input_ll[i][0])
    input_ll[i][1]=int(input_ll[i][1])
