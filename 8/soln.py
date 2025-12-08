# part 1

# import numpy as np
# import heapq

# lines = []
# with open("input.txt", "r") as f:
#     for line in f:
#         line = line.strip()
#         lines.append(np.array([int(x) for x in line.split(",")]))

# dist = []
# circuits = []
# for i in range(len(lines) - 1):
#     for j in range(i+1, len(lines)):
#         # print(lines[i])
#         dist.append([np.linalg.norm(lines[i] - lines[j]), i, j])

# # print(dist)
# heapq.heapify(dist)
# count = 1000
# currCount = 0
# while currCount < count:
#     minDist = heapq.heappop(dist)
#     first = minDist[1]
#     second = minDist[2]
#     firstIdx = -1
#     secondIdx = -1
#     for i in range(len(circuits)):
#         if first in circuits[i]:
#             firstIdx = i
#         if second in circuits[i]:
#             secondIdx = i
    
#     if firstIdx == secondIdx:
#         if firstIdx == -1:
#             circuits.append(set([first, second]))
#     if firstIdx != secondIdx:
#         if firstIdx == -1:
#             circuits[secondIdx].add(first)
#         elif secondIdx == -1:
#             circuits[firstIdx].add(second)
#         else:
#             newSet = circuits[firstIdx].union(circuits[secondIdx])
#             if firstIdx > secondIdx:
#                 del circuits[firstIdx]
#                 del circuits[secondIdx]
#             else: 
#                 del circuits[secondIdx]
#                 del circuits[firstIdx]
#             circuits.append(newSet)
#     currCount += 1

# res = 1
# lengths = []
# for i in circuits:
#     lengths.append(len(i))
# heapq._heapify_max(lengths)

# count = 3
# currCount = 0
# while currCount < count:
#     maxDist = heapq._heappop_max(lengths)
#     res *= maxDist
#     currCount += 1

# print(circuits)
# print(res)

# part 2

import numpy as np
import heapq

lines = []
with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        lines.append(np.array([int(x) for x in line.split(",")]))

dist = []
circuits = []
for i in range(len(lines) - 1):
    for j in range(i+1, len(lines)):
        # print(lines[i])
        dist.append([np.linalg.norm(lines[i] - lines[j]), i, j])

# print(dist)
heapq.heapify(dist)
while True:
    minDist = heapq.heappop(dist)
    first = minDist[1]
    second = minDist[2]
    firstIdx = -1
    secondIdx = -1
    for i in range(len(circuits)):
        if first in circuits[i]:
            firstIdx = i
        if second in circuits[i]:
            secondIdx = i
    
    if firstIdx == secondIdx:
        if firstIdx == -1:
            circuits.append(set([first, second]))
    if firstIdx != secondIdx:
        if firstIdx == -1:
            circuits[secondIdx].add(first)
        elif secondIdx == -1:
            circuits[firstIdx].add(second)
        else:
            newSet = circuits[firstIdx].union(circuits[secondIdx])
            if firstIdx > secondIdx:
                del circuits[firstIdx]
                del circuits[secondIdx]
            else: 
                del circuits[secondIdx]
                del circuits[firstIdx]
            circuits.append(newSet)
    if len(circuits) == 1 and len(circuits[0]) == len(lines):
        print(lines[first], lines[second])
        print(lines[first][0] * lines[second][0])
        break

