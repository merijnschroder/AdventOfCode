WAYPOINTS = ["o", "y", "g", "b", "v", "r"]

with open("2026/day_02/input.txt", "r", encoding="utf-8") as f:
    program = [WAYPOINTS.index(w) for w in list(f.read().strip())]
    for part in [1, 2]:
        curr = 5
        total_distance = 0
        if part == 2:
            program.sort(reverse=True)
        for next in program:
            total_distance += (next - curr - 1) % 6 + 1
            curr = next
        print(f"Result {part}: {total_distance}")
