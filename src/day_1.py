from itertools import product
from operator import itemgetter

nums = {}

unique = set()

with open("../input/day_1.txt") as f:
    for line in f:
        if int(line) not in nums:
            nums[int(line)] = 0

        nums[int(line)] = nums[int(line)] + 1

res_1 = dict(sorted(nums.items(), key=itemgetter(1), reverse=True)[:3])

res_2 = dict(sorted(nums.items(), key=itemgetter(1), reverse=False)[:3])

prod = 1
prod_2 = 1

for n in res_1.keys():
    prod *= n

for n in res_2.keys():
    prod_2 *= n

print(prod)
print(prod_2)
