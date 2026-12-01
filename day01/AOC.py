from collections import Counter
from math import prod

def part1(input):
    return prod(int(k) for k, _ in Counter(input).most_common(3))

def part2(input):
    return prod(int(k) for k, _ in Counter(input).most_common()[-3:])

def main():
    input = open("input.txt", "r").read().splitlines()
    part1_ans = part1(input)
    part2_ans = part2(input)
    print(f"Part 1: {part1_ans}")
    print(f"Part 2: {part2_ans}")

if __name__ == "__main__":
    main()