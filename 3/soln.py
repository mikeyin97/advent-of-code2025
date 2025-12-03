res = 0
## part 1

with open("input.txt", "r") as f:
    for line in f:
        line = [int(x) for x in list(line[:-1])]
        largest_num = max(line[:-13])
        first_idx = line.index(largest_num)

        second_num = max(line[first_idx+1:])
        num = int(str(largest_num) + str(second_num))
        res += num

# print(res)



## part 2
res = 0
def get_largest(l):
    if len(l) == 1:
        return l[0], 0
    largest_num = max(l)
    idx = l.index(largest_num)
    return largest_num, idx


with open("input.txt", "r") as f:
    for line in f:
        curr_res = []
        line = [int(x) for x in line.strip()]
        curr_idx = 0
        for i in range(12):
            end_idx = len(line) - (11 - i)
            # print(curr_idx, end_idx)
            # print(line[curr_idx:end_idx])
            largest_num, rel_idx = get_largest(line[curr_idx:end_idx])
            # print(line[curr_idx:end_idx], end_idx, largest_num)
            curr_idx += rel_idx + 1
            curr_res.append(largest_num)
        num = int("".join(map(str, curr_res)))
        res += num
        print(curr_res, num)
      
        # res += num

print(res)
