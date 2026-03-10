from collections import deque

q=deque()
q.append((1,2))
r,s=q.popleft()
print(r)
print(s)
print(q)
q.append((3,4))
while q:
    print("Hola")