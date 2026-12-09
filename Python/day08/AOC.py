from math import isqrt

def parse_input(input: list[str]) -> tuple[str, int, int]:
    seed = input[0].split()[1]
    start = int(input[1].split()[2])
    length = int(input[2].split()[2])
    return seed, start, length

def part1(input: list[str]) -> str:
    seed, start, length = parse_input(input)
    # print(seed, start, length)
    steps = 1
    while len(seed) < start + length:
        seed += seed[steps - 1:2* steps -1][::-1]
        steps += 1
    
    return seed[start - 1: start + length - 1]

# turns out the way that because of the way the seed is expanded, we can track where the letter
# at a given spot copied its letter. We can trace it back to the iniatial position of the input seed
# givings us the letter without having to expand the input.
def find_letter(seed: str, i: int) -> str:
    while i >= len(seed):
        N = (isqrt(1 + 8*(i - len(seed))) - 1)//2
        i = 2*N - i + len(seed) + N*(N+1)//2
    return seed[i]

def part2(input):
    seed, start, length = parse_input(input)
    start += 100_000_000_000_000
    return "".join([find_letter(seed, i -1) for i in range(start, start + length)])

def main():
    input = open("input.txt", "r").read().splitlines()
    part1_ans = part1(input)
    part2_ans = part2(input)
    print(f"Part 1: {part1_ans}")
    print(f"Part 2: {part2_ans}")

if __name__ == "__main__":
    main()