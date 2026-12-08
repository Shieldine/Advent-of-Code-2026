with open("../input/day_8.txt") as f:
    seed = f.readline().strip().split(" ")[1]
    start_pw = int(f.readline().strip().split(" ")[2])
    len_pw = int(f.readline().strip().split(" ")[2])

longer_start = start_pw + 100000000000000


def expand_pw(s: str, l: int) -> str:
    start = 0
    while len(s) < l:
        s += s[start:start + start + 1][::-1]
        start += 1

    return s


res = expand_pw(seed, start_pw + len_pw)
print(res[start_pw - 1:start_pw + len_pw - 1])
