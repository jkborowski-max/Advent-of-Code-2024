import numpy as np

with open("C:/Users/jkborowski/OneDrive - The Perse School/Programming/Advent of Code/2024/inputs/Day4.txt") as file:
    data = file.read().split("\n")

data = [list(i) for i in data]

array = np.array(data)

def check(arr):
    count = 2
    for row in arr:
        row = "".join(row)
        rc = row
        while "XMAS" in rc:
            index = rc.index("XMAS")
            rc = rc[:index] + rc[index+4:]
            count += 1
        rc = row
        while "SMAX" in rc:
            index = rc.index("SMAX")
            rc = rc[:index] + rc[index+4:]
            count += 1

    return count

tot = check(array)
tot += check(array.T)
s = array.shape[0]
arr = [array.diagonal(i) for i in range(1-s, s)]
tot += check(arr)
arr = [array.T.diagonal(i) for i in range(1-s, s)]
tot += check(arr)

print(tot)