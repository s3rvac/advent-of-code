#
# Advent of Code 2026, day 07, part 1
#

import functools
import re
import textwrap
import unittest


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def parse_input(input):
    locations = {}
    for line in input.strip().split("\n"):
        if m := re.fullmatch(r"(\w+) is at (\d+),(\d+)", line):
            locations[m.group(1)] = ("at", int(m.group(2)), int(m.group(3)))
        elif m := re.fullmatch(r"(\w+) is ([-+\d]+),([-+\d]+) from (\w+)", line):
            locations[m.group(1)] = (
                "from",
                int(m.group(2)),
                int(m.group(3)),
                m.group(4),
            )
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            locations[m.group(1)] = ("between", m.group(2), m.group(3))
        else:
            raise ValueError(f"invalid input line: {line}")
    return locations


def get_shovel_coords(locations):
    # A simple recursive implementation with memoization/caching.
    @functools.cache
    def location_of(place):
        match locations[place]:
            case ("at", x, y):
                return (x, y)
            case ("from", dx, dy, other):
                x, y = location_of(other)
                return x + dx, y + dy
            case ("between", other1, other2):
                x1, y1 = location_of(other1)
                x2, y2 = location_of(other2)
                return (x1 + x2) // 2, (y1 + y2) // 2
        raise AssertionError("should never be reached")

    return location_of("SHOVEL")


def run_program(input):
    locations = parse_input(input)
    x, y = get_shovel_coords(locations)
    return f"{x},{y}"


if __name__ == "__main__":
    result = run_program(read_input())
    print(result)


class Tests(unittest.TestCase):
    def test_program_returns_correct_result_for_example_input(self):
        input = textwrap.dedent(
            """
            A is at 10606,13707
            B is +17,-161 from A
            C is -91,+60 from D
            E is at 10379,13888
            G is +0,-0 from H
            SHOVEL is between F and C
            F is at 9960,13817
            D is between E and B
            """
        )

        result = run_program(input)

        self.assertEqual(result, "10185,13797")
