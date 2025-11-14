from functools import reduce

numbers = [10, 25, 3, 77, 42]

max_value = reduce(lambda x, y: x if x > y else y, numbers)

print(max_value)
