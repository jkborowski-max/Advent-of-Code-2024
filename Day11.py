with open("inputs/Day11.txt") as file:
    data = file.read()

data = map(int, data.split(" "))
stones = {}
for i in data:
    stones[i] = 1
def add(stones, key, val):
    if key in stones:
        stones[key] += val
    else:
        stones[key] = val
def blink(stones):
    new_stones = {}
    for i in stones:
        length = len(str(i))
        if i == 0:
            add(new_stones, 1, stones[i])
        elif length % 2 == 0:
            p1 = int(str(i)[:length//2])
            p2 = int(str(i)[length//2:])
            add(new_stones, p1, stones[i])
            add(new_stones, p2, stones[i])

        else:
            add(new_stones, i*2024, stones[i])
    return new_stones

for i in range(75):
    stones = blink(stones)

print(sum(stones.values()))