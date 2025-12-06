# import re

# rows = []
# with open("input.txt") as f:
#     for line in f:
#         parts = re.split(r"\s+", line.strip())
#         if parts:
#             rows.append(parts)

# cols = list(zip(*rows))

# problems = [list(col) for col in cols]
# res = 0
# for p in problems:
#     operation = p[-1]
#     curr = 0
#     if operation == "*":
#         curr = 1
#     for i in range(len(p) - 1):
#         if operation == "*":
#             curr *= int(p[i])
#         else:
#             curr += int(p[i])
#     res += curr
# print(res)



import re
import math

with open("input.txt") as f:
    lines = [line.rstrip("\n") for line in f]
max_len = max(len(line) for line in lines)
lines = [line.ljust(max_len) for line in lines]
split_indices = [
    i for i in range(max_len)
    if all(line[i] == " " for line in lines)
]
# print(split_indices)

segments = []
for line in lines:
    parts = []
    prev = 0
    for idx in split_indices + [len(line)]:
        parts.append(line[prev:idx])
        prev = idx + 1  
    segments.append(parts)
problems = list(zip(*segments))

res = 0
for p in problems:
    
    nums = []
    for j in range(len(p[0])):
    
        currVal = ""
        for i in range(len(p)-1):
            if p[i][j] != " ":
                currVal += p[i][j]
        nums.append(currVal)
    print(nums)
    operation = p[-1].strip()
    curr = 0
    if operation == "*":
        curr = 1
    for i in range(len(nums)):
        if operation == "*":
            curr *= int(nums[i])
        else:
            curr += int(nums[i])
    res += curr

print(res)