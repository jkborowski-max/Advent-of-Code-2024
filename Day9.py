with open("inputs/Day9.txt") as file:
    data = file.read()

s = []
id = 0
for i in data:
    if id % 2 == 0:
        s.extend([id // 2] * int(i))
    else:
        s.extend([None] * int(i))
    id += 1

for i in reversed(range(len(s))):
    if s[i] != None:
        ind = s.index(None)
        s[ind] = s[i]
    del s[-1]
    if None not in s:
        break

t = 0
for i, j in enumerate(s):
    t += i * j

print(t)
s=[]
id = 0
for i in data:
    if id % 2 == 0:
        s.append(str(id // 2) * int(i))
    else:
        s.append("." * int(i))
    id += 1

left = 0
right = len(s)-1

while True:
    if "." not in s[right]:
        oldl = left
        while True:
            length = len(s[right])
            if "."*length in s[oldl]:
                s[oldl] = s[oldl].replace("."*length, s[right], 1)
                del s[right]
                left = oldl
                break
            else:
                oldl += 1
            if right <= oldl:
                break
    right -= 1
    if right <= left:
        break

print(s)