with open("inputs/Day6.txt") as file:
    data = file.read().split("\n")
    
rows = len(data)
cols = len(data[0])
path = []
obs = []
guard = []
for row in range(rows):
    for col in range(cols):
        char = data[row][col]
        if char == "#":
            obs.append(row + (col * 1j))
        elif char == "^":
            guard = row + (col * 1j)

dl = [-1, 1j, 1, -1j]
d = 0
gc = guard
while True:
    path.append(guard)
    if guard + dl[d] in obs:
        d += 1
        d %= 4
    guard += dl[d]
    if guard.real < 0 or guard.imag < 0 or guard.real >= rows or guard.imag >= cols:
        break

data = [list(i) for i in data]
pathc = path[:]
print(len(set(path)))
t = 0
for i in pathc[1:]:
    guard = gc 
    dobs = obs[:]
    dobs.append(i)
    path = []
    d = 0
    while True:
        path.append([guard, d])
        if guard + dl[d] in dobs:
            d += 1
            d %= 4
        guard += dl[d]
        if [guard, d] in path:
            t += 1
            break
        if guard.real < 0 or guard.imag < 0 or guard.real >= rows or guard.imag >= cols:
            break

print(t)