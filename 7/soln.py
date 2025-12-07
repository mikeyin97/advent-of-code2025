# part 1

# lines = []
# with open("input.txt", "r") as f:
#     for line in f:
#         line = line.strip()
#         lines.append(list(line))

# split = 0
# beams = [0] * len(lines[0])
# for l in lines:
#     for idx in range(len(l)):
#         if l[idx] == "S":
#             beams[idx] = 1
#         elif l[idx] == "^":
#             if beams[idx]:
#                 beams[idx] = 0
#                 if idx - 1 >= 0:
#                     beams[idx - 1] = 1
#                 if idx + 1 < len(l):
#                     beams[idx + 1] = 1
#                 split += 1

# print(split)


lines = []
with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        lines.append(list(line))

beams = [0] * len(lines[0])
for l in lines:
    for idx in range(len(l)):
        if l[idx] == "S":
            beams[idx] = 1
        elif l[idx] == "^":
            if beams[idx]:
                
                if idx - 1 >= 0:
                    beams[idx - 1] += beams[idx]
                if idx + 1 < len(l):
                    beams[idx + 1] +=  beams[idx]
                beams[idx] = 0
    print(beams)
print(sum(beams))