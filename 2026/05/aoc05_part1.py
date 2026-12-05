#
# Advent of Code 2026, day 05, part 1
#

import re
import textwrap
import unittest


def button_from_string(s):
    if m := re.fullmatch(r"\[(\d)\]", s):
        op = int(m.group(1))
        return lambda n: int(str(n) + str(op)) if n != 0 else op
    elif m := re.fullmatch(r"\[\*(\d)\]", s):
        op = int(m.group(1))
        return lambda n: n * op
    elif m := re.fullmatch(r"\[/(\d)\]", s):
        op = int(m.group(1))
        return lambda n: n // op
    elif m := re.fullmatch(r"\[(\d)->(\d)\]", s):
        op1, op2 = int(m.group(1)), int(m.group(2))
        return lambda n: int(str(n).replace(str(op1), str(op2)))
    elif s == "[oct]":
        return lambda n: int(oct(n)[2:])
    elif s == "[bksp]":
        return lambda n: int(str(n)[:-1]) if len(str(n)) > 1 else 0
    else:
        raise ValueError(f"invalid button: {s}")


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def parse_input(input):
    return [button_from_string(s) for s in input.strip().split()]


def compute_numbers_reachable_via_buttons_in_max_steps(buttons, max_steps):
    numbers = {0}
    for _ in range(max_steps):
        for n in numbers.copy():
            for button in buttons:
                numbers.add(button(n))
    return numbers


def run_program(input):
    buttons = parse_input(input)
    return sum(compute_numbers_reachable_via_buttons_in_max_steps(buttons, max_steps=3))


if __name__ == "__main__":
    result = run_program(read_input())
    print(result)


class Tests(unittest.TestCase):
    def test_program_returns_correct_result_for_example_input(self):
        input = textwrap.dedent(
            """
            [9] [*9] [/2] [1->9] [oct] [bksp]
            """
        )

        result = run_program(input)

        self.assertEqual(result, 4268)
