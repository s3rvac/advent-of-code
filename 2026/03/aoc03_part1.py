#
# Advent of Code 2026, day 03, part 1
#

import textwrap
import unittest


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def parse_input(input):
    return [line.strip() for line in input.strip().split("\n")]


def is_square_on_position_with_increment(map, i, j, inc):
    return (
        i + inc < len(map)
        and j + inc < len(map[i])
        and map[i][j] == "#"
        and map[i][j + inc] == "#"
        and map[i + inc][j + inc] == "#"
        and map[i + inc][j] == "#"
    )


def compute_squares_in_map_from_position(map, i, j):
    squares = 0
    for inc in range(1, len(map[i]) - i):
        if is_square_on_position_with_increment(map, i, j, inc):
            squares += 1
    return squares


def compute_squares_in_map(map):
    # Go through the whole map, line by line, character by character. When
    # discovering a tree, look for all the possible squares from that position.
    #
    # It suffices to look for squares in the bottom-right direction (i.e. the
    # originating tree is always at the top-left position). This approach also
    # takes care of duplicates.
    squares = 0
    for i in range(len(map)):
        for j in range(len(map[i])):
            if map[i][j] == "#":
                squares += compute_squares_in_map_from_position(map, i, j)
    return squares


def run_program(input):
    map = parse_input(input)
    return compute_squares_in_map(map)


if __name__ == "__main__":
    result = run_program(read_input())
    print(result)


class Tests(unittest.TestCase):
    def test_program_returns_correct_result_for_example_input1(self):
        input = textwrap.dedent(
            """
            #...#
            .....
            .....
            .....
            #...#
            """
        )

        result = run_program(input)

        self.assertEqual(result, 1)

    def test_program_returns_correct_result_for_example_input2(self):
        input = textwrap.dedent(
            """
            .#..#
            .....
            .....
            .#..#
            .....
            """
        )

        result = run_program(input)

        self.assertEqual(result, 1)

    def test_program_returns_correct_result_for_example_input3(self):
        input = textwrap.dedent(
            """
            .....
            .....
            .##..
            .##..
            .....
            """
        )

        result = run_program(input)

        self.assertEqual(result, 1)

    def test_program_returns_correct_result_for_example_input4(self):
        input = textwrap.dedent(
            """
            #..#
            .##.
            .##.
            #..#
            """
        )

        result = run_program(input)

        self.assertEqual(result, 2)

    def test_program_returns_correct_result_for_example_input5(self):
        input = textwrap.dedent(
            """
            #...#
            .....
            ..#.#
            .....
            #.#.#
            """
        )

        result = run_program(input)

        self.assertEqual(result, 2)

    def test_program_returns_correct_result_for_example_input6(self):
        input = textwrap.dedent(
            """
            #...#..
            .......
            ..#...#
            .......
            #...#..
            .......
            ..#...#
            """
        )

        result = run_program(input)

        self.assertEqual(result, 2)

    def test_program_returns_correct_result_for_example_input7(self):
        input = textwrap.dedent(
            """
            .##..
            .##.#
            .....
            #.##.
            ..##.
            """
        )

        result = run_program(input)

        self.assertEqual(result, 2)

    def test_program_returns_correct_result_for_example_input8(self):
        input = textwrap.dedent(
            """
            #.#.#
            .....
            #.#.#
            .....
            #.#.#
            """
        )

        result = run_program(input)

        self.assertEqual(result, 5)

    def test_program_returns_correct_result_for_example_input9(self):
        input = textwrap.dedent(
            """
            #####
            #####
            #####
            #####
            #####
            """
        )

        result = run_program(input)

        self.assertEqual(result, 30)
