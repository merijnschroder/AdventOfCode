"""Advent of Code 2026, Day 4"""


def find_pattern_length(barcode: str) -> int:
    if (color_count := len(set(barcode.replace("?", "")))) == 0:
        return 1
    if color_count == len(barcode):
        return color_count
    for pattern_length in range(color_count, len(barcode) + 1):
        padding = pattern_length - (len(barcode) % pattern_length)
        padded_barcode = barcode + ("?" * padding)
        sections = [
            padded_barcode[i * pattern_length : (i + 1) * pattern_length]
            for i in range(int(len(padded_barcode) / pattern_length))
        ]
        found = True
        for j in range(pattern_length):
            if len({s[j] for s in sections if s[j] != "?"}) > 1:
                found = False
                break
        if found:
            return pattern_length
    raise ValueError()


with open("2026/day_04/input.txt", "r", encoding="utf-8") as f:
    barcodes = f.read().splitlines()
    print(f"Result 1: {sum([find_pattern_length(b) for b in barcodes])}")
    barcode = "".join(barcodes)
    print(f"Result 2: {find_pattern_length(barcode)}")
