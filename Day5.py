with open("inputs/Day5.txt") as file:
    data = file.read().split("\n\n")

rules = data[0].strip().split("\n")
rules = [[int(j) for j in i.split("|")] for i in rules]

def order(nums):
    for i in range(100):  # brute force? I dont care
        for r1, r2 in rules:
            if r1 in nums and r2 in nums:
                while nums.index(r1) > nums.index(r2):
                    ind = nums.index(r1)
                    nums.remove(r1)
                    nums.insert(ind-1, r1)

    return nums


t = 0
t2 = 0
for i in data[1].split("\n"):
    i = list(map(int, i.split(",")))
    j = order(i[:])
    if j == i:
        t += i[(len(i)-1)//2]
    else:
        t2 += j[(len(i)-1)//2]

print(t)
print(t2)