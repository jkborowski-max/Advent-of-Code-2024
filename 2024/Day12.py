with open("C:/Users/jkborowski/OneDrive - The Perse School/Programming/Advent of Code/2024/inputs/Day12.txt") as file:
    data = file.read().split("\n\n")

data = [i.split("\n") for i in data]
locks = []
keys = []

for i in data:
    if i[0] == "#####":
        locks.append(i)
    else:
        keys.append(i)

def datarise(x, char):
    pins = []
    for c in range(len(x[0])):
        col = []
        for r in range(len(x)):
            col.append(x[r][c])
        pins.append(col.count(char)-1)
    return pins

locks = [datarise(i, "#") for i in locks]
keys = [datarise(i, ".") for i in keys]

t = 0
for lock in locks:
    for key in keys:
        good = True
        for i, j in zip(lock, key):
            if j < i:
                good = False
        if good:
            t += 1

print(t)