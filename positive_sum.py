from functools import reduce

nums = [-5, 10, -3, 7, 0, 4, -2]

pos = filter(lambda x: x > 0, nums)
s = reduce(lambda a, b: a + b, pos)

print(s)
