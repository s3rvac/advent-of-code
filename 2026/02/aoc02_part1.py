#
# Advent of Code 2026, day 02, part 1
#

import unittest


PATTERN = "roygbv"


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def get_robot_travel_distance(instructions):
    # Just go over the pattern (and move to the beginning when reaching the
    # end) until we go over all the instructions in the program.
    i = 1
    for c in instructions:
        while PATTERN[i % len(PATTERN)] != c:
            i += 1
        i += 1
    return i - 1


def run_program(input):
    return get_robot_travel_distance(input.strip())


if __name__ == "__main__":
    result = run_program(read_input())
    print(result)


class Tests(unittest.TestCase):
    def test_program_returns_correct_result_for_example_input1(self):
        input = "obbvb"

        result = run_program(input)

        self.assertEqual(result, 16)

    def test_program_returns_correct_result_for_example_input2(self):
        input = "roygbv"

        result = run_program(input)

        self.assertEqual(result, 11)

    def test_program_returns_correct_result_for_example_input3(self):
        input = "vbgyor"

        result = run_program(input)

        self.assertEqual(result, 30)

    def test_program_returns_correct_result_for_example_input4(self):
        input = "vvvvvv"

        result = run_program(input)

        self.assertEqual(result, 35)
