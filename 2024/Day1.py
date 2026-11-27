with open("C:\\Users\\jkborowski\\OneDrive - The Perse School\\Programming\\Advent of Code\\2024\\inputs\\Day1.txt") as file:
    nums = file.read().split("\n")


nums = [[int(j) for j in i.split("   ")] for i in nums]
n1, n2 = zip(*nums)
n1 = list(n1)
n2 = list(n2)
n1.sort()
n2.sort()
total = 0
for i, j in zip(n1, n2):
    total += abs(i-j)
print(total)

similiarity = 0
for i in n1:
    similiarity += i * n2.count(i)

print(similiarity)