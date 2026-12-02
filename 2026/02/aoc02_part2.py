#
# Advent of Code 2026, day 02, part 2
#

import collections
import unittest


PATTERN = "roygbv"

# A mapping of a letter in a pattern into a list of choices, ordered from the
# best (when it comes to the max distance) to the worst.
BEST_CHOICES = {
    "r": "rvbgyo",
    "o": "orvbgy",
    "y": "yorvbg",
    "g": "gyorvb",
    "b": "bgyorv",
    "v": "vbgyor",
}


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def get_max_robot_travel_distance_after_rearranging(instructions):
    # Get the available instructions (instruction: count) and keep selecting
    # the best choice (from the max distance perspective) until we use all the
    # available instructions.
    available = collections.Counter(instructions)

    def get_best_choice(i):
        for choice in BEST_CHOICES[PATTERN[i % len(PATTERN)]]:
            if available[choice]:
                available[choice] -= 1
                return choice

    i = 0
    while choice := get_best_choice(i):
        i += 1
        while PATTERN[i % len(PATTERN)] != choice:
            i += 1
    return i


def run_program(input):
    return get_max_robot_travel_distance_after_rearranging(input.strip())


if __name__ == "__main__":
    result = run_program(read_input())
    print(result)


class Tests(unittest.TestCase):
    def test_program_returns_correct_result_for_example_input1(self):
        input = "rybryb"

        result = run_program(input)

        self.assertEqual(result, 32)

    def test_program_returns_correct_result_for_example_input2(self):
        input = "vrvbvg"

        result = run_program(input)

        self.assertEqual(result, 33)

    def test_program_returns_correct_result_for_example_input3(self):
        input = "groovyyoyo"

        result = run_program(input)

        self.assertEqual(result, 55)

    def test_program_returns_correct_result_for_example_input4(self):
        input = "roygbvroygbvroygbv"

        result = run_program(input)

        self.assertEqual(result, 103)
