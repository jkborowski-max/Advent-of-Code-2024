with open("inputs/Day7.txt") as file:
    data = file.read().split("\n")

import re
from itertools import product

nums = []
for i in data:
    nums.append(list(map(int, re.findall(r"\d+", i))))

t = 0

add = lambda x, y: x + y
mult = lambda x, y: x * y
conc = lambda x, y: x*(10 ** len(str(y))) + y
ops = [add, mult]

for i in nums:
    things = product([0, 1], repeat=len(i)-2)
    target = i[0]
    for j in things:
        ans = i[1]
        for k, val in zip(j, i[2:]):
            ans = ops[k](ans, val)
        if ans == target:
            t += ans
            break

print(t)
t=0
ops = [add, mult, conc]

for i in nums:
    things = product([0, 1, 2], repeat=len(i)-2)
    target = i[0]
    for j in things:
        ans = i[1]
        for k, val in zip(j, i[2:]):
            ans = ops[k](ans, val)
        if ans == target:
            t += ans
            break

print(t)