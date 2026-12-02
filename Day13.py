with open("inputs/Day13.txt") as file:
    data = file.read().split("\n\n")

import re

secs = []
for i in data:
    i = i.split("\n")
    secs.append([])
    secs[-1].append(list(map(int, re.findall(r"\d+", i[0]))))
    secs[-1].append(list(map(int, re.findall(r"\d+", i[1]))))
    secs[-1].append(list(map(int, re.findall(r"\d+", i[2]))))

t = 0
for sec in secs:
    a = ((sec[2][0]*sec[1][1]) - (sec[1][0] * sec[2][1])) / ((sec[1][1] * sec[0][0]) - (sec[1][0]*sec[0][1]))
    b = (sec[2][0] - (a * sec[0][0])) / sec[1][0]
    if a % 1 == 0 and b % 1 == 0:
        t += (a * 3 + b)

print(int(t))

secs = [[sec[0], sec[1], [sec[2][0]+10000000000000, sec[2][1]+10000000000000]] for sec in secs]

t = 0
for sec in secs:
    a = ((sec[2][0]*sec[1][1]) - (sec[1][0] * sec[2][1])) / ((sec[1][1] * sec[0][0]) - (sec[1][0]*sec[0][1]))
    b = (sec[2][0] - (a * sec[0][0])) / sec[1][0]
    if a % 1 == 0 and b % 1 == 0:
        t += (a * 3 + b)

print(int(t))