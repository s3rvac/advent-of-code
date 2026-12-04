#
# Advent of Code 2026, day 03, part 2
#

import itertools
import textwrap
import unittest


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def parse_input(input):
    return [line.strip() for line in input.strip().split("\n")]


def two_trees_form_square(trees, i1, j1, i2, j2):
    # From two opposite corners of a square (i1, j1) and (i2, j2), find the
    # remaining two corners (i3, j3) and (i4, j4). Then, check that they are
    # existing trees.

    # 0) Opposite corners of a square always have an even sum of coordinates.
    #    For an even sum, the other two corners would be positioned between
    #    cells (at x.5), in which case they cannot form a pair.
    if (i1 + i2 + j1 + j2) % 2 != 0:
        return False

    # 1) Find the center (midpoint).
    im, jm = (i1 + i2) / 2, (j1 + j2) / 2

    # 2) Find the half-diagonal vector from the center to the corner.
    di, dj = i1 - im, j1 - jm

    # 3) Rotate the vector by 90 degrees to get the two remaining corners.
    i3, j3 = im - dj, jm + di
    i4, j4 = im + dj, jm - di

    # 4) Check that the points are existing trees.
    return (i3, j3) in trees and (i4, j4) in trees


def compute_squares_in_map(map):
    trees = set()
    for i in range(len(map)):
        for j in range(len(map[i])):
            if map[i][j] == "#":
                trees.add((i, j))

    # Check all combinations of trees (acting as two opposite corners) if they
    # form a square.
    squares = 0
    for (i1, j1), (i2, j2) in itertools.combinations(trees, 2):
        if two_trees_form_square(trees, i1, j1, i2, j2):
            squares += 1

    # As each tree is included twice (two corners and then the two other
    # corners), we need to halve the number of squares.
    return squares // 2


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
            .#...
            ....#
            .....
            #....
            ...#.
            """
        )

        result = run_program(input)

        self.assertEqual(result, 1)

    def test_program_returns_correct_result_for_example_input5(self):
        input = textwrap.dedent(
            """
            ..#..
            .....
            #...#
            .....
            ..#..
            """
        )

        result = run_program(input)

        self.assertEqual(result, 1)

    def test_program_returns_correct_result_for_example_input6(self):
        input = textwrap.dedent(
            """
            ....#..
            .......
            #......
            .......
            ......#
            .......
            ..#....
            """
        )

        result = run_program(input)

        self.assertEqual(result, 1)

    def test_program_returns_correct_result_for_example_input7(self):
        input = textwrap.dedent(
            """
            #..#..#
            .......
            .......
            #..#..#
            .......
            .......
            #..#..#
            """
        )

        result = run_program(input)

        self.assertEqual(result, 6)

    def test_program_returns_correct_result_for_example_input8(self):
        input = textwrap.dedent(
            """
            ..#....
            ....#..
            .#....#
            ...#...
            #....#.
            ..#....
            ....#..
            """
        )

        result = run_program(input)

        self.assertEqual(result, 6)

    def test_program_returns_correct_result_for_example_input9(self):
        input = textwrap.dedent(
            """
            #.###
            .##.#
            ##.##
            .#.#.
            .##.#
            """
        )

        result = run_program(input)

        self.assertEqual(result, 5)

    def test_program_returns_correct_result_for_example_input10(self):
        input = textwrap.dedent(
            """
            #######
            #######
            #######
            #######
            #######
            #######
            #######
            """
        )

        result = run_program(input)

        self.assertEqual(result, 196)
