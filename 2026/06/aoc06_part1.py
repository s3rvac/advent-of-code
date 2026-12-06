#
# Advent of Code 2026, day 06, part 1
#

import collections
import re
import textwrap
import unittest


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def parse_input(input):
    conns = collections.defaultdict(set)
    for line in input.strip().split("\n"):
        lights = list(map(int, re.split(r"[-,]", line)))
        conns[lights[0]].update(lights[1:])
        for light in lights[1:]:
            conns[light].add(lights[0])
    return conns


def find_light_in_middle(conns):
    # Using the fact that lights on the border have fewer than 4 connections,
    # we keep removing the lights on the border (including their connections)
    # until there is just one light left: the middle one.
    while len(conns) > 1:
        to_remove = set()

        # Store the lights to remove.
        for k, v in conns.items():
            if len(v) < 4:
                to_remove.add(k)

        # Remove the lights.
        for k in to_remove:
            del conns[k]
        for k, v in conns.items():
            v.difference_update(to_remove)

    (middle_light,) = conns
    return middle_light


def run_program(input):
    conns = parse_input(input)
    return find_light_in_middle(conns)


if __name__ == "__main__":
    result = run_program(read_input())
    print(result)


class Tests(unittest.TestCase):
    def test_program_returns_correct_result_for_example_input(self):
        input = textwrap.dedent(
            """
            7-8
            6-9,8
            1-4,6
            5-7,6,2
            9-2,4
            3-1
            8-3
            """
        )

        result = run_program(input)

        self.assertEqual(result, 6)
