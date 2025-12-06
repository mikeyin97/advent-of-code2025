matrix = []
with open("input.txt", "r") as f:
    for line in f:
        matrix.append([x for x in line.strip()])

res = 0
directions = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
# for i in matrix:
#     print(i)

# part 1
for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        if matrix[i][j] == "@":

            count = 0
            for d in directions:
                if i + d[0] >= 0 and i + d[0] < len(matrix) and j + d[1] >= 0 and j + d[1] < len(matrix[0]) and matrix[i+d[0]][j+d[1]] == "@":
                    count += 1
            if count < 4:
                res += 1
                # matrix[i][j] = "x"

for i in matrix:
    print(i)
print(res)


# part 2
toRemove = []
currIter = 0
while currIter == 0 or len(toRemove) != 0:
    toRemove = []
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == "@":

                count = 0
                for d in directions:
                    if i + d[0] >= 0 and i + d[0] < len(matrix) and j + d[1] >= 0 and j + d[1] < len(matrix[0]) and matrix[i+d[0]][j+d[1]] == "@":
                        count += 1
                if count < 4:
                    res += 1
                    toRemove.append([i, j])
    for r in toRemove:
        matrix[r[0]][r[1]] = "x"
    currIter += 1



for i in matrix:
    print(i)
print(res)