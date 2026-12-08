import re
def parse_input(input: list[str]) -> dict[str, ([str], (int, int))]:
    locs = {}
    for line in input:
        match line:
            case inst if m := re.match(r"(\D+) is at (\d+),(\d+)", inst):
                pt, x, y = m.groups()
                locs[pt] = ([], (int(x), int(y)))
            case inst if m := re.match(r"(\D+) is ([-+]?\d+),([-+]?\d+) from (\D+)", inst):
                pt, x, y, d = m.groups()
                locs[pt] = ([d], (int(x), int(y)))
            case inst if m := re.match(r"(\D+) is between (\D+) and (\D+)", inst):
                pt, d1, d2 = m.groups()
                locs[pt] = ([d1, d2], (0,0))
            case _: print(f"no match: {inst}")
    return locs

def find(insts: dict[str, ([str], (int, int))], search: str) -> (int, int):
    depends, (x, y) = insts[search]
    match len(depends):
        case 0:
            return (x, y)
        case 1: 
            (dx, dy) = find(insts, depends[0])
            return (x + dx, y + dy)
        case 2:
            d1, d2 = depends
            (x1, y1) = find(insts, d1)
            (x2, y2) = find(insts, d2)
            xn = (x1 + x2) // 2
            yn = (y1 + y2) // 2
            return (xn,yn)

def part1(input):
    instructions = parse_input(input)
    return find(instructions, "SHOVEL")

def part2(input):
    return 0

def main():
    input = open("input.txt", "r").read().splitlines()
    part1_ans = part1(input)
    part2_ans = part2(input)
    print(f"Part 1: {part1_ans}")
    print(f"Part 2: {part2_ans}")

if __name__ == "__main__":
    main()