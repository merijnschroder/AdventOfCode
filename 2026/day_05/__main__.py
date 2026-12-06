"""Advent of Code 2026, Day 5"""

import re
from math import log


def dec_to_oct(value: int) -> int:
    max_p = int(log(value) / log(8)) if value > 0 else 0
    quotients = []
    for p in range(max_p, -1, -1):
        quotient = int(value / pow(8, p))
        quotients.append(quotient)
        value -= pow(8, p) * quotient
    return int("".join([str(q) for q in quotients]))


def press_button(button, current_value) -> int:
    if re.match(r"^\d+$", button):
        return int((str(current_value) + button).removeprefix("0"))
    elif match := re.match(r"^\*(\d+)$", button):
        return current_value * int(match.group(1))
    elif match := re.match(r"^/(\d+)$", button):
        return int(current_value / int(match.group(1)))
    elif match := re.match(r"^(\d+)->(\d+)$", button):
        return int(str(current_value).replace(match.group(1), match.group(2)))
    elif button == "oct":
        return dec_to_oct(current_value)
    elif button == "bksp":
        str_current_value = str(current_value)[:-1]
        return int(str_current_value) if str_current_value else 0
    raise ValueError()


with open("2026/day_05/input.txt", "r", encoding="utf-8") as f:
    buttons = re.sub(r"[\[\]]", "", f.read()).split(" ")
    values_1 = {0}
    values_2 = {0}
    values_to_consider = {0}
    press_count = 0
    while len(values_to_consider) > 0:
        new_values_to_consider = set()
        for value in values_to_consider:
            for button in buttons:
                new_value = press_button(button, value)
                if new_value < 10_000 and new_value not in values_2:
                    values_2.add(new_value)
                    new_values_to_consider.add(new_value)
                    if press_count < 3:
                        values_1.add(new_value)
        values_to_consider = new_values_to_consider
        press_count += 1
    print(f"Result 1: {sum(values_1)}")
    print(f"Result 2: {sum(values_2)}")
