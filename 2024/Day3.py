with open("C:/Users/jkborowski/OneDrive - The Perse School/Programming/Advent of Code/2024/inputs/Day3.txt") as file:
    data = file.read()


dc = data[:]
indexes = []
while "mul" in dc:
    indexes.append(dc.index("mul"))
    dc = list(dc)
    del dc[indexes[-1]:indexes[-1]+3]
    dc = "".join(dc)

chrs = "0123456789,"
summed = 0
for i in indexes:
    ch = i+1
    txt = ""
    while dc[ch] in chrs:
        txt += dc[ch]
        ch += 1
    if dc[ch] == ")":
        txt = txt.split(",")
        if len(txt) == 2:
            if txt[0].isdigit() and txt[1].isdigit():
                txt = [int(i) for i in txt]
                summed += txt[0] * txt[1]

print(summed)

dos = []
donts = []
