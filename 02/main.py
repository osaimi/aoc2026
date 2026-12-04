import collections

waypoints = list("roygbv")
"""
n = 6
idx = 0
at r:
    r(0): 6 = n - idx
    v(5): 5
    b(4): 4
    g(3): 3
    y(2): 2
    o(1): 1

###
n = 6
idx = 1
at o:
    r(0): 6 = n - idx
    v(5): 5
    b(4): 4
    g(3): 3
    y(2): 2
    o(1): 1 = 6

"""
program = ""

with open("./input.txt") as f:
    program = list(f.read().strip())

steps = 0
idx = 0

for ins in program:
    while True:
        idx = (idx + 1) % len(waypoints)
        steps += 1
        if waypoints[idx] == ins:
            break


# part 2
counter = collections.Counter(program)
res = 0
idx = 0

for ins in range(len(program)):

    for i in range(len(waypoints)):
        new_idx = (idx - i) % len(waypoints)

        if counter[waypoints[new_idx]] != 0:
            counter[waypoints[new_idx]] -= 1
            res += 6 - i
            idx = new_idx
            break

print(res)


