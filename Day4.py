import numpy as np

with open("inputs/Day4.txt") as file:
    data = file.read().strip().split("\n")

data = [list(i) for i in data]

array = np.array(data)

t = 0
def check(rows):
    global t
    for i in rows:
        i = "".join(i)
        t += i.count("XMAS") + i.count("SAMX")

def get_diags(arr):
    diags = []
    for i in range(-len(arr[0])+1, len(arr)):
        diags.append(arr.diagonal(i))
    return diags

check(array)
check(array.T)
check(get_diags(array))
check(get_diags(np.fliplr(array)))

print(t)

t = 0
def check(arr):
    global t
    posm = [[-1, -1], [-1, 1]]
    poss = [[1, -1], [1, 1]]

    for row in range(1, len(arr[0])-1):
        for col in range(1, len(arr)-1):
            if arr[row,col] == "A":
                good = True
                for i in posm:
                    if arr[row-i[0], col-i[1]] != "M":
                        good = False
                for i in poss:
                    if arr[row-i[0], col-i[1]] != "S":
                        good = False
                if good:
                    t += 1

for _ in range(4):
    check(array)
    array = np.rot90(array)

print(t)