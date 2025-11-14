salaries = [800, 1200, 1500, 600, 2000]

filtered = list(filter(lambda x: x > 1000, salaries))

result = list(map(lambda x: x * 1.15, filtered))

print(filtered)
print(result)
