
lines = []

with open("input.txt") as f:
    lines = [int(line) for line in f.readlines()]

count = {}
for num in lines:
    count[num] = count.setdefault(num, 0) + 1

keys = list(count.keys())
keys.sort(key=lambda x: count[x], reverse=True)

p1 = p2 = 1

for i in range(3):
    p1 *= keys[i]
    p2 *= keys[-1 - i]

print(p1)
print(p2)


