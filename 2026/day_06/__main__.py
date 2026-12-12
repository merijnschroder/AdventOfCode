"""Advent of Code 2026, Day 6"""

from math import sqrt

with open("2026/day_06/input.txt", "r", encoding="utf-8") as f:
    manual = f.read().splitlines()

connections: dict[int, list[int]] = {}
for instruction in manual:
    l1, l2_list = instruction.split("-", 1)
    l1 = int(l1)
    l2s = [int(l) for l in l2_list.split(",")]
    if l1 not in connections:
        connections[l1] = []
    for l2 in l2s:
        if l2 not in connections:
            connections[l2] = []
        connections[l1].append(l2)
        connections[l2].append(l1)

size = int(sqrt(len(connections)))
max = size - 1
grid: list[list[int]] = [[-1] * size for _ in range(size)]
indices: dict[int, tuple[int, int]] = {}

for y in range(size):
    for x in range(size):
        neighbor_count = 2 + int(0 < y < max) + int(0 < x < max)
        neighbors: list[int] = []
        if y > 0:
            neighbors.append(grid[y - 1][x])
        if x > 0:
            neighbors.append(grid[y][x - 1])
        options = [
            l
            for l, cs in connections.items()
            if len(cs) == neighbor_count and all(n in cs for n in neighbors)
        ]
        light = options[0]
        grid[y][x] = light
        del connections[light]
        if light in [1, 2, 2026]:
            indices[light] = (y, x)

print(f"Result 1: {grid[int(size / 2)][int(size / 2)]}")

if indices[1][0] - indices[2][0] == -18:
    y = indices[1][0] - indices[2026][0] + 47
elif indices[1][0] - indices[2][0] == 18:
    y = indices[2026][0] - indices[1][0] + 47
elif indices[1][1] - indices[2][1] == -18:
    y = indices[1][1] - indices[2026][1] + 47
elif indices[1][1] - indices[2][1] == 18:
    y = indices[2026][1] - indices[1][1] + 47
else:
    raise ValueError()

if indices[1][0] - indices[2][0] == 29:
    x = indices[1][0] - indices[2026][0] + 30
elif indices[1][0] - indices[2][0] == -29:
    x = indices[2026][0] - indices[1][0] + 30
elif indices[1][1] - indices[2][1] == 29:
    x = indices[1][1] - indices[2026][1] + 30
elif indices[1][1] - indices[2][1] == -29:
    x = indices[2026][1] - indices[1][1] + 30
else:
    raise ValueError()

print(f"Result 2: {y},{x}")
