with open("C:/Users/jkborowski/OneDrive - The Perse School/Programming/Advent of Code/2024/inputs/Day2.txt") as file:
    data = file.read().split("\n")

safe = 0
for line in data:
    line = line.split(" ")
    line = [int(i) for i in line]
    previous = line[0]
    good = True
    direction = line[1] - line[0]
    if direction > 0:
        direction = 1
    elif direction < 0:
        direction = -1
    else:
        direction = 0
    for number in line[1:]:
        if 1 <= (number - previous) * direction <= 3:
            previous = number
        else:
            good = False

    if good:
        safe += 1

print(safe)

safe = 0
for line in data:
    line = line.split(" ")
    line = [int(i) for i in line]
    previous = line[0]
    good = True
    direction = line[1] - line[0]
    if direction > 0:
        direction = 1
    elif direction < 0:
        direction = -1
    else:
        direction = 0
    for number in line[1:]:
        if 1 <= (number - previous) * direction <= 3:
            previous = number   
        else:
            good = False
    if good:
        ok = True
    else:
        ok = False
    if not good:
        for i in range(len(line)):
            nl = line[:]
            del nl[i]
            previous = nl[0]
            good = True
            direction = nl[1] - nl[0]
            if direction > 0:
                direction = 1
            elif direction < 0:
                direction = -1
            else:
                direction = 0
            for number in nl[1:]:
                    if 1 <= (number - previous) * direction <= 3:
                        previous = number   
                    else:
                        good = False
            if good:
                ok = True

    if ok:
        safe += 1

print(safe)