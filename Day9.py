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