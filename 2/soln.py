input_val = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
with open("input.txt", "r") as f:
    for line in f:
        input_val = line


# part 1
res = 0
intervals = input_val.split(",")
for i in intervals:
    first, last = i.split("-")
    first = int(first)
    last = int(last)
    for num in range(first, last+1):
        str_num = str(num)
        if len(str_num) % 2 == 0:
            if str_num[:len(str_num)//2] == str_num[len(str_num)//2:]:
                res += int(str_num)
                # print(str_num)
print(res)


def repeated_seq(str_num, n):
    l = len(str_num)
    if l % n != 0:
        return False
    seq_len = l // n
    seq = str_num[:seq_len]  
    return seq * n == str_num

# part 2
res = 0
intervals = input_val.split(",")
for i in intervals:
    first, last = i.split("-")
    first = int(first)
    last = int(last)
    for num in range(first, last+1):
        str_num = str(num)
        for val in range(2, len(str_num)+1):
            # print(str_num, val)
            if repeated_seq(str_num, val):
                # print(str_num, val)
                res += int(str_num)
                break
print(res)