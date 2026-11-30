with open("inputs/Day10.txt") as file:
    data = file.read().split("\n")
rows = len(data)
cols = len(data[0])
zeros = []
for row, line in enumerate(data):
    for col, ch in enumerate(line):
        if ch == "0":
            zeros.append(row + (col * 1j))

directions = [-1, 1, 1j, -1j]
t = []

def path(pos):
    global t
    current = int(data[int(pos.real)][int(pos.imag)])
    if current == 9 and pos not in t[-1]:
        t[-1].append(pos)
    for i in directions:
        nextpos = pos + i
        if 0 <= nextpos.real < rows and 0 <= nextpos.imag < cols:
            next = data[int(nextpos.real)][int(nextpos.imag)]
            if next.isdigit():
                next = int(next)
                if next == current + 1:
                    path(nextpos)

for i in zeros:
    t.append([])
    path(i)
print(sum([len(i) for i in t]))

t = []

def path(pos):
    global t
    current = int(data[int(pos.real)][int(pos.imag)])
    if current == 9:
        t.append(pos)
    for i in directions:
        nextpos = pos + i
        if 0 <= nextpos.real < rows and 0 <= nextpos.imag < cols:
            next = data[int(nextpos.real)][int(nextpos.imag)]
            if next.isdigit():
                next = int(next)
                if next == current + 1:
                    path(nextpos)

for i in zeros:
    path(i)
print(len(t))