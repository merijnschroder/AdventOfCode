"""Advent of Code 2026, Day 1"""

with open("2026/day_01/input.txt", "r", encoding="utf-8") as f:
    counts: dict[int, int] = {}
    for id in f:
        id = int(id)
        counts[id] = counts[id] + 1 if id in counts else 1
    for max in (True, False):
        sorted_ids = sorted(counts.items(), key=lambda x: x[1], reverse=max)
        answer = sorted_ids[0][0] * sorted_ids[1][0] * sorted_ids[2][0]
        print(f"Result {1 if max else 2}: {answer}")
