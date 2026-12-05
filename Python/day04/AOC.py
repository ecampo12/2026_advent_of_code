def shortest_instr_seq(barcode):
    n = len(barcode)

    for width in range(1, n + 1):
        chunks = [barcode[i:i + width] for i in range(0, n, width)]
        match = True
        for pos in range(width):
            known = {chunk[pos] for chunk in chunks if pos < len(chunk) and chunk[pos] != "?"}
            if len(known) > 1:
                match = False
                break

        if match:
            return width

    return float("inf")

def part1(input):
    return sum([shortest_instr_seq(barcode) for barcode in input])

def part2(input):
    return shortest_instr_seq(''.join(barcode for barcode in input))

def main():
    input = open("input.txt", "r").read().splitlines()
    part1_ans = part1(input)
    part2_ans = part2(input)
    print(f"Part 1: {part1_ans}")
    print(f"Part 2: {part2_ans}")

if __name__ == "__main__":
    main()