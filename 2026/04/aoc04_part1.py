#
# Advent of Code 2026, day 04, part 1
#

import itertools
import re
import textwrap
import unittest


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def parse_input(input):
    return input.strip().split("\n")


def get_required_number_of_instructions_for_barcode(barcode):
    if set(barcode) == {"?"}:
        # Only question marks -> we can choose any single color.
        return 1

    # Try all the possible sequences of colors that appear in the barcode
    # (there is no point in trying colors that do no appear in the barcode;
    # those are irrelevant).
    possible_colors = set(barcode) - {"?"}
    for n in range(len(possible_colors), len(barcode)):
        for seq in itertools.product(possible_colors, repeat=n):
            seq = "".join(seq)
            pattern = barcode.replace("?", ".") + ".*"
            if re.fullmatch(pattern, seq * len(barcode)):
                return len(seq)

    # No better option that the barcode itself.
    return len(barcode)


def run_program(input):
    barcodes = parse_input(input)
    return sum(map(get_required_number_of_instructions_for_barcode, barcodes))


if __name__ == "__main__":
    result = run_program(read_input())
    print(result)


class Tests(unittest.TestCase):
    def test_program_returns_correct_result_for_example_input(self):
        input = textwrap.dedent(
            """
            rgbrgbrgbr
            ?rv
            o??v???y
            ??bg?v??
            ??b?????
            ???
            """
        )

        result = run_program(input)

        self.assertEqual(result, 16)
