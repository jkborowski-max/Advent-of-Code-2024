with open("inputs/Day8.txt") as file:
    data = file.read().split("\n")

from itertools import combinations
rows = len(data)
cols = len(data[0])

freqs = {}
for ip, i in enumerate(data):
    for jp, j in enumerate(i):
        if j != ".":
            if j not in freqs:
                freqs[j] = []
            freqs[j].append(ip + (jp * 1j))

ant = []
for freq in freqs:
    spots = freqs[freq]
    combs = combinations(spots, 2)
    for comb in combs:
        gap = comb[1] - comb[0]
        ant.append(comb[0]-gap)
        ant.append(comb[1]+gap)

nant = []
for i in ant:
    if i.real >= 0 and i.real < rows and i.imag >= 0 and i.imag < cols and i not in nant:
        nant.append(i)

print(len(nant))

ant = []
for freq in freqs:
    spots = freqs[freq]
    combs = combinations(spots, 2)
    for comb in combs:
        gap = comb[1] - comb[0]
        c = 0
        while True:
            pos = comb[0] + (gap * c)
            if pos.real >= 0 and pos.real < rows and pos.imag >= 0 and pos.imag < cols:
                if pos not in ant:
                    ant.append(pos)
            else:
                break
            c -= 1
        c = 0
        while True:
            pos = comb[1] + (gap * c)
            if pos.real >= 0 and pos.real < rows and pos.imag >= 0 and pos.imag < cols:
                if pos not in ant:
                    ant.append(pos)
            else:
                break
            c += 1

print(len(ant))