#
# Advent of Code 2026, day 04, part 2
#

import textwrap
import unittest


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def parse_input(input):
    return "".join(input.strip().split("\n"))


def get_required_number_of_instructions_for_barcode(barcode):
    # We try every length of a sequence of colors (1, 2, ...). For each that
    # length, we split the barcode into that many parts, and then check that
    # each "column" matches, meaning that there is either '?' or the same color
    # in every part.
    for n in range(1, len(barcode)):
        parts = [barcode[i : i + n] for i in range(0, len(barcode), n)]

        valid = True
        for i in range(len(parts[0])):
            colors = {part[i] for part in parts if 0 <= i < len(part)}
            if len(colors - {"?"}) > 1:
                valid = False
                break

        if valid:
            return n

    # No better option that the barcode itself.
    return len(barcode)


def run_program(input):
    barcode = parse_input(input)
    return get_required_number_of_instructions_for_barcode(barcode)


if __name__ == "__main__":
    result = run_program(read_input())
    print(result)


class Tests(unittest.TestCase):
    def test_program_returns_correct_result_for_example_input(self):
        input = textwrap.dedent(
            """
            rro??
            ?g
            ?g???
            ??r?????
            ??g?
            ??
            yy?v?o
            ???v
            b?g??
            ?y??v?or
            ????r?o
            ??
            ?????
            ?r??v?r
            """
        )

        result = run_program(input)

        self.assertEqual(result, 16)
