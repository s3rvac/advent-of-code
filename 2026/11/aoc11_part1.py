#
# Advent of Code 2026, day 11, part 1
#

import operator
import re
import textwrap
import unittest


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def parse_intruction(line):
    m = re.fullmatch(
        #        i           op1    j                   op2   k
        r"acc = (acc|-?\d+) (\+|-) (acc|-?\d+)( if acc (<|>) (-?\d+))?",
        line,
    )
    assert m is not None, f"invalid input: {line}"

    i = "acc" if m.group(1) == "acc" else int(m.group(1))
    op1 = operator.add if m.group(2) == "+" else operator.sub
    j = "acc" if m.group(3) == "acc" else int(m.group(3))
    instr = lambda acc: op1(acc if i == "acc" else i, acc if j == "acc" else j)

    if m.group(4) is None:
        return instr

    op2 = operator.lt if m.group(5) == "<" else operator.gt
    k = "acc" if m.group(6) == "acc" else int(m.group(6))
    return lambda acc: instr(acc) if op2(acc, k) else acc


def parse_input(input):
    return list(map(parse_intruction, input.strip().split("\n")))


def compute_acc(instructions, acc):
    for instr in instructions:
        acc = instr(acc)
    return acc


def run_program(input, acc=2026):
    instructions = parse_input(input)
    return compute_acc(instructions, acc)


if __name__ == "__main__":
    result = run_program(read_input())
    print(result)


class Tests(unittest.TestCase):
    def test_program_returns_correct_result_for_example_input(self):
        input = textwrap.dedent(
            """
            acc = acc + 48 if acc < 460
            acc = 1538 - acc
            acc = 2109 - acc if acc > 1055
            acc = acc + 513
            acc = acc + -8 if acc > 1554
            acc = 3937 - acc
            acc = 4773 - acc if acc > 2385
            acc = acc + 1 if acc > 2380
            acc = 4765 - acc if acc < 2382
            acc = acc + -1 if acc < 2384
            acc = 4769 - acc if acc < 2385
            acc = acc + -359
            """
        )

        result = run_program(input)

        self.assertEqual(result, 3545)
