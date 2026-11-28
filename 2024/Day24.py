import re

with open("C:/Users/jkborowski/OneDrive - The Perse School/Programming/Advent of Code/2024/inputs/Day24.txt") as file:
    data = file.read().split("\n\n")

sec1, sec2 = data
gates = {}
sec1 = sec1.split("\n")
sec2 = sec2.split("\n")

for i in sec1:
    key = i[:3]
    value = int(i[-1])
    gates[key] = bool(value)

while sec2 != []:
    for i in sec2:
        lg = re.findall(r"[A-Z]+", i)[0]
        gs = re.findall(r"[a-z0-9]{3}", i)
        if gs[0] in gates and gs[1] in gates:
            gs[0] = gates[gs[0]]
            gs[1] = gates[gs[1]]
            if lg == "OR":
                val = gs[0] or gs[1]
            if lg == "XOR":
                val = not gs[0] == gs[1]
            if lg == "AND":
                val = gs[0] and gs[1]
            gates[gs[2]] = val
            sec2.remove(i)

g = sorted(gates)
num = 0
p = 1
for i in g:
    if i.startswith("z"):
        if gates[i]:
            num += p
        p *= 2

print(num)