curr = 50
res = 0

## part 1
with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        # print(line[:])
        dir = line[0]
        num = int(line[1:])
        if dir == "R":
            curr = (curr + num) % 100
        else:
            curr = (curr - num) % 100
        if curr == 0:
            res += 1
print(res)

curr = 50
res = 0
with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        # print(line[:])
        dir = line[0]
        num = int(line[1:])
        if dir == "R":
            res += (curr + num) // 100
            curr = (curr + num) % 100
        else:
            res -= (curr - num) // 100
            curr = (curr - num) % 100
print(res)

