import pytest
from AOC import *

# @pytest.mark.skip(reason="Not implemented")
@pytest.mark.parametrize("puzzle_input,display_value,expected",
    [
        ("[3]", 0, 3),
        ("[3]", 3, 33),
        ("[*11]", 0, 0),
        ("[*11]", 3, 33),
        ("[/7]", 118, 16),
        ("[/7]", 16, 2),
        ["[1->8]", 101, 808],
        ["[0->8]", 0, 8],
        ("[oct]", 123, 173),
        ("[oct]", 173, 255),
        ("[bksp]", 26, 2),
        ("[bksp]", 2, 0),
        ("[*2]", 4096, 8192),
        ("[*2]", 8192, 8192)
    ])
def test_microwave(puzzle_input, display_value, expected):
    """Test microwave on example input."""
    t = Microwave([puzzle_input], display_value)
    t.run()
    assert t.display_val == expected

# @pytest.mark.skip(reason="Not implemented")
@pytest.mark.parametrize("puzzle_input,expected",
    [
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", 4268),
    ])
def test_part1(puzzle_input, expected):
    """Test part 1 on example input."""
    assert part1(puzzle_input) == expected

# @pytest.mark.skip(reason="Not implemented")
@pytest.mark.parametrize("puzzle_input,expected",
    [
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", 35332647),
    ])
def test_part2(puzzle_input, expected):
    """Test part 2 on example input."""
    assert part2(puzzle_input) == expected
