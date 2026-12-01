#
# Advent of Code 2026, day 01, part 2
#

import collections
import functools
import heapq
import operator
import textwrap
import unittest


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def parse_input(input):
    return map(int, input.strip().split("\n"))


def get_top_least_common_numbers(numbers, top=3):
    counts = collections.Counter(numbers)
    return heapq.nsmallest(top, counts, key=counts.get)


def run_program(input):
    numbers = parse_input(input)
    top3 = get_top_least_common_numbers(numbers, top=3)
    return functools.reduce(operator.mul, top3)


if __name__ == "__main__":
    result = run_program(read_input())
    print(result)


class Tests(unittest.TestCase):
    def test_program_returns_correct_result_for_example_input(self):
        input = textwrap.dedent(
            """
            57
            57
            55
            57
            76
            78
            57
            45
            43
            78
            43
            76
            43
            78
            57
            45
            57
            76
            43
            43
            76
            """
        )

        result = run_program(input)

        self.assertEqual(result, 193050)
