from operator import itemgetter

nums = {}

with open("../input/day_1.txt") as f:
    for line in f:
        if int(line) not in nums:
            nums[int(line)] = 0

        nums[int(line)] = nums[int(line)] + 1

res_1 = dict(sorted(nums.items(), key=itemgetter(1), reverse=True)[:3])
res_2 = dict(sorted(nums.items(), key=itemgetter(1), reverse=False)[:3])

prod, prod_2 = 1, 1

for n, m in zip(res_1.keys(), res_2.keys()):
    prod *= n
    prod_2 *= m

print(prod)
print(prod_2)
