#
# Advent of Code 2026, day 11, part 2
#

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
    op1 = m.group(2)
    j = "acc" if m.group(3) == "acc" else int(m.group(3))

    if m.group(4) is None:
        return (i, op1, j, None, None)

    op2 = m.group(5)
    k = "acc" if m.group(6) == "acc" else int(m.group(6))
    return (i, op1, j, op2, k)


def parse_input(input):
    return list(map(parse_intruction, input.strip().split("\n")))


def find_num_of_inputs_producing_number(instructions, n):
    # Gist: We go over all the instructions in reverse and keep a list of
    # intervals of numbers that are possible to reach by applying each
    # instruction inverse (e.g. if it adds, we subtract). Conditional
    # instructions need separate handling as we need to cover case when the
    # instruction is executed and when it is not executed. After we go over all
    # the instructions, we simply count the numbers in the final list of
    # intervals.

    INF = 10000000000000000000

    # Returns an intersection of two closed intervals of the form
    # (a, b), where a <= b.
    def intersect(interval1, interval2):
        new_min = max(interval1[0], interval2[0])
        new_max = min(interval1[1], interval2[1])
        return (new_min, new_max) if new_min <= new_max else None

    # Merges adjacent intervals in the given list of intervals together.
    def merge(intervals):
        merged = []
        for a, b in sorted(intervals):
            if merged and a <= merged[-1][1] + 1:
                if b > merged[-1][1]:
                    merged[-1] = (merged[-1][0], b)
            else:
                merged.append((a, b))
        return merged

    # Applies the given instruction on all the intervals.
    def apply_instruction(intervals, instr):
        i, op1, j, op2, k = instr
        new_intervals = []
        for a, b in intervals:
            if i == "acc":
                inverse = (a - j, b - j)
            else:
                inverse = (i - b, i - a)

            if op2 is None:
                # The instruction is unconditional.
                new_intervals.append(inverse)
                continue

            # The instruction is conditional.
            if op2 == "<":
                range = (-INF, k - 1)
                complement = (k, INF)
            else:
                range = (k + 1, INF)
                complement = (-INF, k)

            # A case for when the instruction is executed.
            if new_interval := intersect(inverse, range):
                new_intervals.append(new_interval)

            # A case for when the instruction is NOT executed.
            if new_interval := intersect((a, b), complement):
                new_intervals.append(new_interval)
        return new_intervals

    intervals = [(n, n)]
    for instr in reversed(instructions):
        intervals = apply_instruction(intervals, instr)
        intervals = merge(intervals)

    result = 0
    for a, b in intervals:
        result += b - a + 1
    return result


def run_program(input, n=2026):
    instructions = parse_input(input)
    return find_num_of_inputs_producing_number(instructions, n)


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

        self.assertEqual(result, 40)
