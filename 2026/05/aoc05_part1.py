#
# Advent of Code 2026, day 05, part 1
#

import re
import textwrap
import unittest


class Button:
    @staticmethod
    def from_string(s):
        if m := re.fullmatch(r"\[(\d)\]", s):
            return AppendButton(int(m.group(1)))
        elif m := re.fullmatch(r"\[\*(\d)\]", s):
            return MultButton(int(m.group(1)))
        elif m := re.fullmatch(r"\[/(\d)\]", s):
            return DivButton(int(m.group(1)))
        elif m := re.fullmatch(r"\[(\d)->(\d)\]", s):
            return ReplaceButton(int(m.group(1)), int(m.group(2)))
        elif s == "[oct]":
            return OctButton()
        elif s == "[bksp]":
            return BkspButton()
        else:
            raise ValueError(f"invalid button: {s}")


class AppendButton(Button):
    def __init__(self, op):
        self.op = op

    def apply(self, n):
        return int(str(n) + str(self.op)) if n != 0 else self.op


class MultButton(Button):
    def __init__(self, op):
        self.op = op

    def apply(self, n):
        return n * self.op


class DivButton(Button):
    def __init__(self, op):
        self.op = op

    def apply(self, n):
        return n // self.op


class ReplaceButton(Button):
    def __init__(self, op1, op2):
        self.op1 = op1
        self.op2 = op2

    def apply(self, n):
        return int(str(n).replace(str(self.op1), str(self.op2)))


class OctButton(Button):
    def apply(self, n):
        return int(oct(n)[2:])


class BkspButton(Button):
    def apply(self, n):
        s = str(n)
        return int(s[:-1]) if len(s) > 1 else 0


def read_input():
    with open("input", encoding="utf-8") as f:
        return f.read()


def parse_input(input):
    return [Button.from_string(s) for s in input.strip().split()]


def compute_numbers_reachable_via_buttons_in_max_steps(buttons, max_steps):
    numbers = {0}
    for _ in range(max_steps):
        for n in numbers.copy():
            for button in buttons:
                numbers.add(button.apply(n))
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
