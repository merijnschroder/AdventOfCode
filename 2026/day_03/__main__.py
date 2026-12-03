with open("2026/day_03/input.txt", "r", encoding="utf-8") as f:
    map = [l.replace("\n", "") for l in f]
    squares_1 = squares_2 = 0
    for y, row in enumerate(map):
        for x, pos in enumerate(row):
            if pos != "#":
                continue
            for y_1 in range(y, len(map)):
                y_delta = y_1 - y
                if (x_2 := x - y_delta) < 0:
                    break
                for x_1 in range(x + 1, len(row)):
                    if map[y_1][x_1] != "#":
                        continue
                    x_delta = x_1 - x
                    y_2 = y + x_delta
                    if (y_3 := y_2 + y_delta) >= len(map):
                        break
                    x_3 = x_2 + x_delta
                    if map[y_2][x_2] == "#" and map[y_3][x_3] == "#":
                        squares_1 += 1 if y_delta == 0 else 0
                        squares_2 += 1
    print(f"Result 1: {squares_1}")
    print(f"Result 2: {squares_2}")
