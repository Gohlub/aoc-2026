"""Run this Advent of Code solution with uv.

From this problem's directory, save the puzzle input as input.txt and run:
    uv run solution.py

To use the puzzle's sample, paste it into example.txt and run:
    uv run solution.py example.txt

From the project root, you can also run a day directly:
    uv run problems/day01/solution.py

The default input.txt lives beside this file. A path supplied on the command
line is relative to your working directory, or it can be an absolute path.

To start another day, run this from the project root and change day02 as needed:
    cp -R problems/_template problems/day02
"""

import argparse
from pathlib import Path


def parse_input(text: str) -> list[str]:
    """Split into lines, preserving spaces and interior blank lines."""
    return text.splitlines()


def part1(lines: list[str]) -> int | str | None:
    """Return the answer to part 1."""
    return None


def part2(lines: list[str]) -> int | str | None:
    """Return the answer to part 2."""
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Solve this day's puzzle.")
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("input.txt"),
        help="input file (default: input.txt beside this script)",
    )
    args = parser.parse_args()
    try:
        text = args.input.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"Could not read {args.input}: {error}\n")

    lines = parse_input(text)
    for number, solve in enumerate((part1, part2), start=1):
        answer = solve(lines)
        print(f"Part {number}: {answer if answer is not None else 'not implemented'}")


if __name__ == "__main__":
    main()
