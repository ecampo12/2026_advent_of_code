import pytest
from AOC import *

@pytest.mark.parametrize("puzzle_input,expected",
    [
        (["57", "57", "55", "57", "76", "78", "57", "45", "43", "78", "43", "76", "43", "78", "57", "45", "57", "76", "43", "43", "76"], 186276),
    ])
def test_part1(puzzle_input, expected):
    """Test part 1 on example input."""
    assert part1(puzzle_input) == expected

@pytest.mark.parametrize("puzzle_input,expected",
    [
        (["57", "57", "55", "57", "76", "78", "57", "45", "43", "78", "43", "76", "43", "78", "57", "45", "57", "76", "43", "43", "76"], 193050),
    ])
def test_part2(puzzle_input, expected):
    """Test part 2 on example input."""
    assert part2(puzzle_input) == expected
