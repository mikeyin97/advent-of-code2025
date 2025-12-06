import bisect

ranges = []
nums = []

with open("input.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

split_idx = next(i for i, line in enumerate(lines) if "-" not in line)
for line in lines[:split_idx]:
    start, end = map(int, line.split("-"))
    ranges.append((start, end))
nums = [int(x) for x in lines[split_idx:]]

ranges.sort()

merged = []
for start, end in ranges:
    if not merged or start > merged[-1][1]:
        merged.append([start, end])
    else:
        merged[-1][1] = max(merged[-1][1], end)
ranges = merged

# part 1
# starts = [r[0] for r in ranges]
# ends = [r[1] for r in ranges]


# fresh = 0
# for num in nums:
#     i = bisect.bisect_right(starts, num) - 1
#     print(i)
#     if i >= 0 and ends[i] >= num:
#         fresh += 1

# print(fresh)

# part 2
print(ranges)
res = 0
for i in ranges:
    res += (i[1] - i[0] + 1)
print(res)