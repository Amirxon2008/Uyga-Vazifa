from functools import reduce

words = ["hi", "python", "world"]

lengths = list(map(len, words))

total = reduce(lambda a, b: a + b, lengths)

print(total)
    