#
# Advent of Code 2026, day 08, part 1
#

import re
import textwrap
import unittest


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def parse_input(input):
    m = re.fullmatch(
        r"Seed: ([a-z]+);Password start: (\d+);Password length: (\d+)",
        input.strip().replace("\n", ";"),
    )
    assert m is not None, "invalid input"
    return (
        m.group(1),
        int(m.group(2)),
        int(m.group(3)),
    )


def compute_password(seed, pw_start, pw_length):
    n = 0
    while len(seed) < (pw_start + pw_length - 1):
        seed += seed[n : n + n + 1][::-1]
        n += 1
    return seed[pw_start - 1 : pw_start + pw_length - 1]


def run_program(input):
    seed, pw_start, pw_length = parse_input(input)
    return compute_password(seed, pw_start, pw_length)


if __name__ == "__main__":
    result = run_program(read_input())
    print(result)


class Tests(unittest.TestCase):
    def test_program_returns_correct_result_for_example_input(self):
        input = textwrap.dedent(
            """
            Seed: abcde
            Password start: 60
            Password length: 8
            """
        )

        result = run_program(input)

        self.assertEqual(result, "dceacbed")
