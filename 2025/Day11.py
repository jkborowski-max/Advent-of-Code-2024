with open("C:\\Users\\jkborowski\\OneDrive - The Perse School\\Programming\\Advent of Code\\2025\\inputs\\Day11.txt") as file:
    stuff = file.read().split("\n")

stuffs = {}
for i in stuff:
    i = i.split(":")
    key = i[0]
    values = i[1].split(" ")[1:]
    stuffs[key] = values

count = 0

def go(path):
    global count
    paths = stuffs[path]
    for i in paths:
        if i == "out":
            count += 1
        else:
            go(i)

go("you")
print(count)