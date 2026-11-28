with open("inputs/Day23.txt") as file:
    data = file.read().split("\n")

pairs = [i.split("-") for i in data]

def check(val, set, p):
    if len(set) >= 3:
        if val in set[0]:
            return set
        else:
            return False
    for i in p:
        if val in i:
            i = i[:]
            set.append(i[:])
            p.remove(i)
            i.remove(val)
            return check(i[0], set, p)

print(check("kh", [], pairs[:]))